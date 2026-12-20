"""Tests for pandas None/NaN/empty-DataFrame safety across data and question helpers."""

import unittest
from datetime import datetime, timezone
from unittest.mock import patch

import pandas as pd

from data.data_processing import proverbs as proverbs_mod
from data.data_processing.data_loading import (
    load_data_exercise,
    load_data_question,
    load_data_unit,
    load_question_text,
)
from data.data_processing.exercises import (
    does_unit_exercise_exist,
    get_category_from_exercise,
    get_exercises_by_level,
    get_level_from_exercise,
    get_subcategory_from_exercise,
    is_exercise_input,
)
from data.data_processing.paths import df_units
from data.data_processing.pre_processing import (
    pre_processing_praesens,
    pre_processing_praeteritum,
)
from data.data_processing.synonyms import get_list_of_synonyms_for_feedback
from data.data_processing.units import Unit
from users.progress.feedback_exercise_completed import (
    filter_existing_incorrect,
    get_feedback_exercise,
    get_incorrect_answers,
)
from users.questions.content_format import (
    format_correction,
    format_feedback,
    format_hint,
    format_options_word_order,
    format_prompt,
    format_question,
    get_combination_from_question_text,
)
from users.questions.normalization import (
    get_correct_answer,
    is_user_answer_correct,
    search_for_main_synonym,
)
from users.users.models import User, UserExerciseState, db
from webapp.app_factory import create_app


class PandasSafetyTests(unittest.TestCase):
    def setUp(self):
        self.app = create_app(
            database_uri="sqlite:///:memory:",
            secret_key="test-secret",
            generate_anki=False,
        )
        self.app.config["TESTING"] = True
        self.client = self.app.test_client()

    def tearDown(self):
        with self.app.app_context():
            db.session.remove()
            db.drop_all()

    def test_csv_reads_preserve_literal_na_strings_without_nan_drift(self):
        # nomen.csv contains literal "N/A" levels; keep_default_na=False keeps them as strings.
        nomen_df = df_units[Unit.nomen]
        self.assertIn("N/A", set(nomen_df["level"]))
        self.assertFalse(nomen_df["level"].isna().any())

        # load_data_unit must work even on units without an 'exercise' column.
        loaded_nomen = load_data_unit(Unit.nomen)
        self.assertFalse(loaded_nomen.empty)

    def test_string_and_invalid_exercise_ids_are_handled_safely(self):
        df_int = load_data_exercise("genus", 1)
        df_str = load_data_exercise("genus", "1")
        self.assertEqual(len(df_int), len(df_str))
        self.assertGreater(len(df_str), 0)

        self.assertTrue(load_data_exercise("genus", "not-a-number").empty)
        self.assertTrue(load_data_exercise("unknown_unit", 1).empty)

        self.assertEqual(get_level_from_exercise("genus", "1"), get_level_from_exercise("genus", 1))
        self.assertEqual(get_level_from_exercise("genus", "bad"), "N/A")
        self.assertEqual(get_category_from_exercise("genus", "bad"), "N/A")
        self.assertEqual(get_subcategory_from_exercise("genus", "bad"), "N/A")
        self.assertTrue(does_unit_exercise_exist("genus", "1"))
        self.assertFalse(does_unit_exercise_exist("genus", "bad"))
        self.assertEqual(is_exercise_input("genus", "1"), is_exercise_input("genus", 1))

    def test_get_exercises_by_level_returns_empty_dataframe_not_none(self):
        empty_df = get_exercises_by_level("NON_EXISTENT_LEVEL")
        self.assertIsInstance(empty_df, pd.DataFrame)
        self.assertTrue(empty_df.empty)

    def test_preprocessing_handles_empty_dataframes_safely(self):
        empty_praesens = df_units[Unit.praesens].iloc[0:0].copy()
        res_p = pre_processing_praesens(empty_praesens)
        self.assertTrue(res_p.empty)
        self.assertIn("Nr", res_p.columns)
        self.assertIn("answer", res_p.columns)
        self.assertIn("person", res_p.columns)

        empty_praet = df_units[Unit.praeteritum].iloc[0:0].copy()
        res_pt = pre_processing_praeteritum(empty_praet, 2)
        self.assertTrue(res_pt.empty)
        self.assertIn("answer", res_pt.columns)

    def test_stale_or_missing_question_ids_do_not_crash_formatters_or_checkers(self):
        stale_qid = 999999
        self.assertIsNone(load_data_question("genus", 1, stale_qid))
        self.assertIsNone(load_question_text("genus", 1, stale_qid))
        self.assertIsNone(format_question("genus", 1, "english", stale_qid))
        self.assertIsNone(format_feedback("genus", 1, "english", stale_qid))
        self.assertEqual(format_hint("genus", 1, "english", stale_qid), "")
        self.assertIsNone(format_options_word_order("wortstellung", 1, stale_qid))
        self.assertIsNone(format_prompt("praepositionen", 1, "english", stale_qid, "test"))
        self.assertEqual(get_correct_answer("genus", 1, stale_qid, "english"), "")
        self.assertFalse(is_user_answer_correct("genus", 1, stale_qid, "der", "english"))
        self.assertIsInstance(
            get_list_of_synonyms_for_feedback("gut", "adjektive", 1, stale_qid, exercise_is_synonym=True),
            list,
        )

    def test_word_order_handles_whitespace_only_german_string(self):
        fake_row = pd.Series({"german": "   "})
        with patch("users.questions.content_format.load_data_question", return_value=fake_row):
            self.assertEqual(format_options_word_order("wortstellung", 1, 1), [])

    def test_proverbs_and_synonym_search_handle_empty_and_nan(self):
        with patch.object(proverbs_mod, "df_proverbs", pd.DataFrame(columns=["german", "english", "french"])):
            self.assertIsNone(proverbs_mod.get_random_proverb())
            self.assertIsNone(proverbs_mod.get_text_proverb("english"))

        nan_synonyms = pd.DataFrame({"unit": ["genus"], "input": [float("nan")], "output": [float("nan")]})
        self.assertEqual(search_for_main_synonym("haus", "genus", df=nan_synonyms), "haus")

    def test_completed_exercise_handles_missing_row_and_stale_incorrect_ids(self):
        with self.app.app_context():
            user = User(email="stale@example.com")
            user.set_password("password123")
            db.session.add(user)
            db.session.commit()
            user_id = user.id

        self.client.post("/signin", data={"email": "stale@example.com", "password": "password123"})

        # Missing DB row -> get_incorrect_answers returns {} (never None)
        with self.app.test_request_context():
            from flask_login import login_user

            login_user(db.session.get(User, user_id))
            self.assertEqual(get_incorrect_answers({}, "genus", 1), {})

        # DB row with 1 valid incorrect Nr + 1 stale Nr removed from CSV
        valid_nr = int(load_data_exercise("genus", 1)["Nr"].iloc[0])
        now = datetime.now(timezone.utc)
        with self.app.app_context():
            row = UserExerciseState(
                user_id=user_id,
                unit="genus",
                exercise=1,
                state={
                    "correct_nrs": [valid_nr],
                    "incorrect": {
                        str(valid_nr): {"answer": "wrong1", "translation": "", "cefr_level": "", "commentary": ""},
                        "999999": {"answer": "wrong_stale", "translation": "", "cefr_level": "", "commentary": ""},
                    },
                    "score": 0.5,
                    "total_questions": 1,
                },
                updated_at=now,
                completed_at=now,
            )
            db.session.add(row)
            db.session.commit()

        filtered = filter_existing_incorrect("genus", 1, {str(valid_nr): {"answer": "wrong1"}, "999999": {"answer": "stale"}})
        self.assertEqual(list(filtered.keys()), [str(valid_nr)])

        feedbacks = get_feedback_exercise({}, "genus", 1, "english", filtered)
        self.assertEqual(len(feedbacks), 1)

        # Full HTTP render of completed exercise page must succeed cleanly without IndexError
        resp = self.client.get("/unit/genus/exercise/1?lang=en")
        self.assertEqual(resp.status_code, 200)
        html = resp.get_data(as_text=True)
        self.assertIn("wrong1", html)
        self.assertNotIn("wrong_stale", html)

    def test_preposition_pair_format_correction_handles_valid_and_edge_cases(self):
        # Verb isolation: arbeiten bei (Nr=1) mistaken for als -> explains arbeiten als
        corr_verb_iso = format_correction(
            "praepositionen_verben", 1, "english", "incorrect", "als", "arbeiten _____", question_id=1
        )
        self.assertIn("arbeiten als", corr_verb_iso)
        self.assertTrue(corr_verb_iso.startswith("<br><br><i>"))

        # Ambiguous isolation question: arbeiten als (Nr=8) mistaken for bei -> explains arbeiten bei
        corr_verb_ambig = format_correction(
            "praepositionen_verben", 1, "english", "incorrect", "bei", "arbeiten _____", question_id=8
        )
        self.assertIn("arbeiten bei", corr_verb_ambig)

        # Verb context: Er arbeitet _____ einer großen Firma. (ex 2, Nr=11) mistaken for als
        corr_verb_ctx = format_correction(
            "praepositionen_verben",
            2,
            "french",
            "incorrect",
            "als",
            "Er arbeitet _____ einer großen Firma.",
            question_id=11,
        )
        self.assertIn("arbeiten als", corr_verb_ctx)
        self.assertIn("travailler", corr_verb_ctx)

        # ASCII umlaut & contraction normalization: schreiben an (Nr=5) mistaken for "ueber" / "übers"
        corr_umlaut = format_correction(
            "praepositionen_verben", 1, "english", "incorrect", "ueber", "schreiben _____", question_id=5
        )
        self.assertIn("schreiben über", corr_umlaut)

        corr_contracted = format_correction(
            "praepositionen_verben", 1, "english", "incorrect", "übers", "schreiben _____", question_id=5
        )
        self.assertIn("schreiben über", corr_contracted)

        # Same combination via contraction (beim -> bei for arbeiten bei) must NOT duplicate explanation
        self.assertEqual(
            format_correction(
                "praepositionen_verben", 1, "english", "incorrect", "beim", "arbeiten _____", question_id=1
            ),
            "",
        )

        # Adjective pair: wütend auf (ex 5, Nr=77) mistaken for über -> explains wütend über
        corr_adj = format_correction(
            "praepositionen_adjektive", 5, "english", "incorrect", "über", "wütend _____", question_id=77
        )
        self.assertIn("wütend über", corr_adj)

        # Noun pair: die Entscheidung für (ex 1, Nr=5) mistaken for gegen -> explains die Entscheidung gegen
        corr_noun = format_correction(
            "praepositionen_nomen", 1, "english", "incorrect", "gegen", "die Entscheidung _____", question_id=5
        )
        self.assertIn("die Entscheidung gegen", corr_noun)

        # Non-existent pair, writing exercise, None/empty inputs, stale IDs -> cleanly return ""
        self.assertEqual(
            format_correction(
                "praepositionen_verben", 1, "english", "incorrect", "ohne", "arbeiten _____", question_id=1
            ),
            "",
        )
        self.assertEqual(
            format_correction("praepositionen_verben", 3, "english", "incorrect", "als", "", question_id=41),
            "",
        )
        self.assertEqual(
            format_correction("praepositionen_verben", 1, "english", "incorrect", None, "arbeiten _____", question_id=1),
            "",
        )
        self.assertEqual(
            format_correction("praepositionen_verben", 1, "english", "incorrect", "als", "", question_id=999999),
            "",
        )
        self.assertEqual(get_combination_from_question_text("praepositionen_verben", "", "als"), "")
        self.assertEqual(get_combination_from_question_text("praepositionen_verben", "arbeiten _____", None), "")


if __name__ == "__main__":
    unittest.main()
