"""Tests for the Mix Isolation Exercises setting and pooled isolation flow."""

import re
import unittest
from unittest.mock import patch

from data.data_processing.data_loading import load_data_exercise
from data.data_processing.exercises import (
    Subcategory,
    get_sibling_exercises_by_subcategory,
    get_sibling_isolation_exercises,
)
from data.data_processing.total_questions import total_question_exercises
from users.questions.normalization import get_correct_answer
from users.users.models import User, UserExerciseState, db
from webapp.app_factory import create_app


def _extract_hidden_input(html: str, name: str) -> str | None:
    match = re.search(rf'name="{re.escape(name)}"\s+value="([^"]*)"', html)
    return match.group(1) if match else None


class MixIsolationExercisesTests(unittest.TestCase):
    def setUp(self):
        self.app = create_app(
            database_uri="sqlite:///:memory:",
            secret_key="test-secret",
            generate_anki=False,
            secure_cookies=False,
        )
        self.app.config["TESTING"] = True
        self.client = self.app.test_client()

    def tearDown(self):
        with self.app.app_context():
            db.session.remove()
            db.drop_all()

    def _create_and_login_user(self, email="mixed@example.com", password="password123"):
        with self.app.app_context():
            user = User(email=email)
            user.set_password(password)
            db.session.add(user)
            db.session.commit()
            user_id = user.id

        resp = self.client.post("/signin", data={"email": email, "password": password})
        self.assertEqual(resp.status_code, 302)
        return user_id

    def _set_settings(self, **kwargs):
        resp = self.client.post("/api/settings", json=kwargs)
        self.assertEqual(resp.status_code, 200)
        return resp.get_json()

    def test_setting_defaults_false_and_toggles(self):
        # Anonymous default
        resp = self.client.get("/api/settings")
        self.assertEqual(resp.status_code, 200)
        self.assertFalse(resp.get_json()["mix_isolation_exercises"])

        # Toggle on anonymously
        updated = self._set_settings(mix_isolation_exercises=True)
        self.assertTrue(updated["mix_isolation_exercises"])

        # Authenticated default & toggle
        self._create_and_login_user()
        resp = self.client.get("/api/settings")
        self.assertFalse(resp.get_json()["mix_isolation_exercises"])

        updated = self._set_settings(mix_isolation_exercises=True)
        self.assertTrue(updated["mix_isolation_exercises"])

        # Settings page renders the toggle
        page = self.client.get("/settings")
        self.assertEqual(page.status_code, 200)
        self.assertIn("mix-isolation-exercises-toggle", page.get_data(as_text=True))

    def test_sibling_lookup_for_konnektoren_b1(self):
        self.assertEqual(get_sibling_isolation_exercises("konnektoren", 9), [9, 11, 13])
        self.assertEqual(get_sibling_isolation_exercises("konnektoren", 11), [9, 11, 13])
        self.assertEqual(get_sibling_isolation_exercises("konnektoren", 10), [])
        self.assertEqual(get_sibling_isolation_exercises("konnektoren", 1), [1])

    def test_off_by_default_and_non_isolation_or_single_sibling_not_mixed(self):
        # Off by default -> normal title, no question_exercise hidden field
        resp = self.client.get("/unit/konnektoren/exercise/9")
        html = resp.get_data(as_text=True)
        self.assertIn("Exercise 9", html)
        self.assertNotIn("B1 Isolation Mixed", html)
        self.assertIsNone(_extract_hidden_input(html, "question_exercise"))

        # Turn ON
        self._set_settings(mix_isolation_exercises=True)

        # Non-isolation exercise (context) stays normal
        ctx_html = self.client.get("/unit/konnektoren/exercise/10").get_data(as_text=True)
        self.assertIn("Exercise 10", ctx_html)
        self.assertNotIn("Isolation Mixed", ctx_html)
        self.assertIsNone(_extract_hidden_input(ctx_html, "question_exercise"))

        # Single isolation exercise in level (konnektoren A1 has only ex 1) stays normal
        single_html = self.client.get("/unit/konnektoren/exercise/1").get_data(as_text=True)
        self.assertIn("Exercise 1", single_html)
        self.assertNotIn("Isolation Mixed", single_html)
        self.assertIsNone(_extract_hidden_input(single_html, "question_exercise"))

    def test_mixed_mode_title_counter_and_french_translation(self):
        self._set_settings(mix_isolation_exercises=True)
        expected_total = sum(total_question_exercises["konnektoren"][ex] for ex in (9, 11, 13))

        # English guidance + exercise page
        guidance_html = self.client.get("/guidance/unit/konnektoren/exercise/9").get_data(as_text=True)
        self.assertIn("B1 Isolation Mixed", guidance_html)
        self.assertIn(f"0/{expected_total}", guidance_html)

        ex_html = self.client.get("/unit/konnektoren/exercise/9").get_data(as_text=True)
        self.assertIn("B1 Isolation Mixed", ex_html)
        self.assertIn(f"0/{expected_total}", ex_html)
        q_ex = _extract_hidden_input(ex_html, "question_exercise")
        self.assertIn(int(q_ex), (9, 11, 13))

        # French title
        self.client.get("/lang/fr")
        fr_html = self.client.get("/unit/konnektoren/exercise/9").get_data(as_text=True)
        self.assertIn("B1 Isolation mélangée", fr_html)

    def test_authenticated_full_pool_with_silent_background_completion(self):
        user_id = self._create_and_login_user()
        self._set_settings(mix_isolation_exercises=True, feedback_enabled=True)

        # Pre-populate konnektoren 9, 11, 13 so each has ONLY 1 unanswered question left!
        remaining_by_ex = {}
        with self.app.app_context():
            for ex in (9, 11, 13):
                df = load_data_exercise("konnektoren", ex)
                all_nrs = [int(nr) for nr in df["Nr"].tolist()]
                remaining_nr = all_nrs[-1]
                remaining_by_ex[ex] = remaining_nr
                done_nrs = all_nrs[:-1]
                db.session.add(
                    UserExerciseState(
                        user_id=user_id,
                        unit="konnektoren",
                        exercise=ex,
                        state={"correct_nrs": done_nrs, "incorrect": {}},
                    )
                )
            db.session.commit()

        # Submit an incorrect answer first on whichever question is picked, then answer all 3 remaining
        first_html = self.client.get("/unit/konnektoren/exercise/9").get_data(as_text=True)
        first_ex = int(_extract_hidden_input(first_html, "question_exercise"))
        first_nr = int(_extract_hidden_input(first_html, "nr"))
        self.assertEqual(first_nr, remaining_by_ex[first_ex])

        wrong_resp = self.client.post(
            "/check/konnektoren/exercise/9",
            data={"nr": str(first_nr), "question_exercise": str(first_ex), "answer": "definitely_wrong"},
            follow_redirects=True,
        )
        self.assertEqual(wrong_resp.status_code, 200)
        wrong_html = wrong_resp.get_data(as_text=True)
        self.assertIn("B1 Isolation Mixed", wrong_html)
        self.assertNotIn("All questions have been successfully answered!", wrong_html)

        # Answer 2 of the 3 remaining questions correctly -> each should silently finish in background!
        completed_order = []
        for step in range(2):
            page_html = self.client.get("/unit/konnektoren/exercise/9").get_data(as_text=True)
            q_ex = int(_extract_hidden_input(page_html, "question_exercise"))
            q_nr = int(_extract_hidden_input(page_html, "nr"))
            self.assertNotIn(q_ex, completed_order)
            self.assertEqual(q_nr, remaining_by_ex[q_ex])

            correct = get_correct_answer("konnektoren", q_ex, q_nr, "english").split("/")[0]
            resp = self.client.post(
                "/check/konnektoren/exercise/9",
                data={"nr": str(q_nr), "question_exercise": str(q_ex), "answer": correct},
                follow_redirects=True,
            )
            self.assertEqual(resp.status_code, 200)
            resp_html = resp.get_data(as_text=True)
            # Still shows feedback page (NOT completed screen) because siblings remain
            self.assertIn("B1 Isolation Mixed", resp_html)
            self.assertIn("Next Question", resp_html)
            self.assertNotIn("All questions have been successfully answered!", resp_html)

            completed_order.append(q_ex)

            # Verify that sibling was silently finalized in DB
            with self.app.app_context():
                row = UserExerciseState.query.filter_by(
                    user_id=user_id, unit="konnektoren", exercise=q_ex
                ).first()
                self.assertIsNotNone(row)
                self.assertIsNotNone(row.completed_at)
                self.assertIn("score", row.state)

        # Now only 1 sibling remains across [9, 11, 13]
        last_ex = ({9, 11, 13} - set(completed_order)).pop()
        page_html = self.client.get("/unit/konnektoren/exercise/9").get_data(as_text=True)
        self.assertEqual(int(_extract_hidden_input(page_html, "question_exercise")), last_ex)
        last_nr = int(_extract_hidden_input(page_html, "nr"))
        self.assertEqual(last_nr, remaining_by_ex[last_ex])

        # Answer the very last question -> NOW completion page should appear!
        correct = get_correct_answer("konnektoren", last_ex, last_nr, "english").split("/")[0]
        final_resp = self.client.post(
            "/check/konnektoren/exercise/9",
            data={"nr": str(last_nr), "question_exercise": str(last_ex), "answer": correct},
            follow_redirects=True,
        )
        self.assertEqual(final_resp.status_code, 200)
        final_html = final_resp.get_data(as_text=True)
        self.assertIn("B1 Isolation Mixed", final_html)
        self.assertIn("All questions have been successfully answered!", final_html)
        self.assertIn("Incorrect answers:", final_html)
        self.assertIn('name="reset_pool" value="true"', final_html)

        with self.app.app_context():
            for ex in (9, 11, 13):
                row = UserExerciseState.query.filter_by(
                    user_id=user_id, unit="konnektoren", exercise=ex
                ).first()
                self.assertIsNotNone(row.completed_at)

    def test_anonymous_silent_completion_with_feedback_disabled(self):
        self._set_settings(mix_isolation_exercises=True, feedback_enabled=False)

        # Pre-fill anonymous session so konnektoren 9, 11, 13 each have 1 question left
        remaining_by_ex = {}
        with self.client.session_transaction() as sess:
            sess["konnektoren"] = {}
            for ex in (9, 11, 13):
                df = load_data_exercise("konnektoren", ex)
                all_nrs = [str(int(nr)) for nr in df["Nr"].tolist()]
                remaining_by_ex[ex] = all_nrs[-1]
                sess["konnektoren"][str(ex)] = {"progress": all_nrs[:-1], "falses": []}

        # Answer first two -> stays on exercise_page with inline feedback and next sibling question
        seen_ex = set()
        for _ in range(2):
            html = self.client.get("/unit/konnektoren/exercise/9").get_data(as_text=True)
            q_ex = int(_extract_hidden_input(html, "question_exercise"))
            q_nr = _extract_hidden_input(html, "nr")
            self.assertNotIn(q_ex, seen_ex)
            self.assertEqual(q_nr, remaining_by_ex[q_ex])

            correct = get_correct_answer("konnektoren", q_ex, int(q_nr), "english").split("/")[0]
            resp = self.client.post(
                "/check/konnektoren/exercise/9",
                data={"nr": q_nr, "question_exercise": str(q_ex), "answer": correct},
                follow_redirects=True,
            )
            resp_html = resp.get_data(as_text=True)
            self.assertIn("B1 Isolation Mixed", resp_html)
            self.assertNotIn("All questions have been successfully answered!", resp_html)
            self.assertIn("Correct", resp_html)
            seen_ex.add(q_ex)

            # Finished sibling recorded result in session
            with self.client.session_transaction() as sess:
                self.assertIn("result", sess["konnektoren"][str(q_ex)])

        # Answer last one -> completion screen
        html = self.client.get("/unit/konnektoren/exercise/9").get_data(as_text=True)
        last_ex = int(_extract_hidden_input(html, "question_exercise"))
        last_nr = _extract_hidden_input(html, "nr")
        correct = get_correct_answer("konnektoren", last_ex, int(last_nr), "english").split("/")[0]
        final_html = self.client.post(
            "/check/konnektoren/exercise/9",
            data={"nr": last_nr, "question_exercise": str(last_ex), "answer": correct},
            follow_redirects=True,
        ).get_data(as_text=True)
        self.assertIn("All questions have been successfully answered!", final_html)
        self.assertIn("100%", final_html)

    def test_nr_collision_unit_tracks_progress_on_exact_source_exercise(self):
        user_id = self._create_and_login_user(email="imperativ@example.com")
        self._set_settings(mix_isolation_exercises=True, feedback_enabled=False)

        # imperativ A1 [1..6] all share Nr=1..N; answer question_exercise=2, nr=1
        correct = get_correct_answer("imperativ", 2, 1, "english").split("/")[0]
        resp = self.client.post(
            "/check/imperativ/exercise/1",
            data={"nr": "1", "question_exercise": "2", "answer": correct},
            follow_redirects=True,
        )
        self.assertEqual(resp.status_code, 200)

        with self.app.app_context():
            row1 = UserExerciseState.query.filter_by(user_id=user_id, unit="imperativ", exercise=1).first()
            row2 = UserExerciseState.query.filter_by(user_id=user_id, unit="imperativ", exercise=2).first()
            self.assertIsNone(row1)
            self.assertIsNotNone(row2)
            self.assertEqual(row2.state["correct_nrs"], [1])

    def test_different_instructions_in_same_level_render_matching_instruction(self):
        self._set_settings(mix_isolation_exercises=True)

        # pronomen A1 has [1 (nominative), 4 (accusative), 7 (dative)]
        seen_instructions = {}
        for _ in range(40):
            html = self.client.get("/unit/pronomen/exercise/1").get_data(as_text=True)
            q_ex = int(_extract_hidden_input(html, "question_exercise"))
            seen_instructions[q_ex] = html
            if len(seen_instructions) == 3:
                break

        self.assertEqual(set(seen_instructions.keys()), {1, 4, 7})
        self.assertIn("nominative", seen_instructions[1].lower())
        self.assertIn("accusative", seen_instructions[4].lower())
        self.assertIn("dative", seen_instructions[7].lower())

    def test_reset_pool_clears_all_siblings_while_single_reset_only_clears_one(self):
        user_id = self._create_and_login_user(email="resetpool@example.com")
        self._set_settings(mix_isolation_exercises=True)

        with self.app.app_context():
            for ex in (9, 11, 13):
                db.session.add(
                    UserExerciseState(
                        user_id=user_id,
                        unit="konnektoren",
                        exercise=ex,
                        state={"correct_nrs": [1], "incorrect": {}},
                    )
                )
            db.session.commit()

        # Single reset (without reset_pool) only clears exercise 9
        self.client.post("/reset/konnektoren/exercise/9", data={})
        with self.app.app_context():
            remaining = {
                row.exercise
                for row in UserExerciseState.query.filter_by(user_id=user_id, unit="konnektoren").all()
            }
            self.assertEqual(remaining, {11, 13})

        # Pool reset clears all remaining siblings [9, 11, 13]
        self.client.post("/reset/konnektoren/exercise/9", data={"reset_pool": "true"})
        with self.app.app_context():
            remaining = UserExerciseState.query.filter_by(user_id=user_id, unit="konnektoren").all()
            self.assertEqual(remaining, [])

    def test_short_writing_setting_independent_and_in_same_section(self):
        # Defaults false
        resp = self.client.get("/api/settings")
        payload = resp.get_json()
        self.assertFalse(payload["mix_isolation_exercises"])
        self.assertFalse(payload["mix_short_writing_exercises"])

        # Settings page places both toggles inside the same section
        settings_html = self.client.get("/settings").get_data(as_text=True)
        self.assertIn("Mix Exercises", settings_html)
        section_match = re.search(
            r'<div class="section no-border">\s*<h2>Mix Exercises</h2>(.*?)</div>',
            settings_html,
            re.DOTALL,
        )
        self.assertIsNotNone(section_match)
        self.assertIn("mix-isolation-exercises-toggle", section_match.group(1))
        self.assertIn("mix-short-writing-exercises-toggle", section_match.group(1))

        # Enabling only short_writing leaves isolation unmixed and mixes short_writing
        self._set_settings(mix_isolation_exercises=False, mix_short_writing_exercises=True)
        iso_html = self.client.get("/unit/konnektoren/exercise/9").get_data(as_text=True)
        self.assertIn("Exercise 9", iso_html)
        self.assertNotIn("B1 Isolation Mixed", iso_html)

        sw_html = self.client.get("/unit/konnektoren/exercise/16").get_data(as_text=True)
        self.assertIn("B1 Short Writing Mixed", sw_html)
        q_ex = int(_extract_hidden_input(sw_html, "question_exercise"))
        self.assertIn(q_ex, (16, 17, 18, 19))

        # Single-sibling short_writing level (konnektoren A1 ex 3) stays unmixed
        single_sw = self.client.get("/unit/konnektoren/exercise/3").get_data(as_text=True)
        self.assertIn("Exercise 3", single_sw)
        self.assertNotIn("Short Writing Mixed", single_sw)

        # French title for short_writing mixed
        self.client.get("/lang/fr")
        sw_fr = self.client.get("/unit/konnektoren/exercise/16").get_data(as_text=True)
        self.assertIn("B1 Rédaction mélangée", sw_fr)

    def test_short_writing_full_pool_silent_completion_and_reset(self):
        self.assertEqual(
            get_sibling_exercises_by_subcategory("konnektoren", 16, Subcategory.short_writing),
            [16, 17, 18, 19],
        )

        user_id = self._create_and_login_user(email="shortwriting@example.com")
        self._set_settings(mix_short_writing_exercises=True, feedback_enabled=False)

        # Leave 1 unanswered question in each of konnektoren 16, 17, 18, 19
        remaining_by_ex = {}
        with self.app.app_context():
            for ex in (16, 17, 18, 19):
                df = load_data_exercise("konnektoren", ex)
                all_nrs = [int(nr) for nr in df["Nr"].tolist()]
                remaining_by_ex[ex] = all_nrs[-1]
                db.session.add(
                    UserExerciseState(
                        user_id=user_id,
                        unit="konnektoren",
                        exercise=ex,
                        state={"correct_nrs": all_nrs[:-1], "incorrect": {}},
                    )
                )
            db.session.commit()

        incorrect_ai = {
            "inquiry_correct": "no",
            "meaning_coherent": "no",
            "translation": "Wrong sentence",
            "cefr_level": "A2",
            "commentary": "Try using the connector properly.",
        }
        correct_ai = {
            "inquiry_correct": "yes",
            "meaning_coherent": "yes",
            "translation": "Correct sentence",
            "cefr_level": "B1",
            "commentary": "Good job!",
        }

        # Submit one incorrect writing answer first
        html = self.client.get("/unit/konnektoren/exercise/16").get_data(as_text=True)
        first_ex = int(_extract_hidden_input(html, "question_exercise"))
        first_nr = int(_extract_hidden_input(html, "nr"))
        with patch("webapp.routes.exercises.get_response_from_prompt", return_value=incorrect_ai):
            resp = self.client.post(
                "/check/konnektoren/exercise/16",
                data={"nr": str(first_nr), "question_exercise": str(first_ex), "answer": "Falscher Satz."},
                follow_redirects=True,
            )
        self.assertEqual(resp.status_code, 200)
        resp_html = resp.get_data(as_text=True)
        self.assertIn("B1 Short Writing Mixed", resp_html)
        self.assertIn("Try using the connector properly.", resp_html)

        # Answer first 3 siblings correctly -> each finishes silently in background
        completed = []
        with patch("webapp.routes.exercises.get_response_from_prompt", return_value=correct_ai):
            for _ in range(3):
                page_html = self.client.get("/unit/konnektoren/exercise/16").get_data(as_text=True)
                q_ex = int(_extract_hidden_input(page_html, "question_exercise"))
                q_nr = int(_extract_hidden_input(page_html, "nr"))
                self.assertNotIn(q_ex, completed)
                self.assertEqual(q_nr, remaining_by_ex[q_ex])

                resp = self.client.post(
                    "/check/konnektoren/exercise/16",
                    data={"nr": str(q_nr), "question_exercise": str(q_ex), "answer": "Richtiger Satz."},
                    follow_redirects=True,
                )
                fb_html = resp.get_data(as_text=True)
                self.assertIn("B1 Short Writing Mixed", fb_html)
                self.assertIn("Next Question", fb_html)
                self.assertNotIn("All questions have been successfully answered!", fb_html)
                completed.append(q_ex)

                with self.app.app_context():
                    row = UserExerciseState.query.filter_by(
                        user_id=user_id, unit="konnektoren", exercise=q_ex
                    ).first()
                    self.assertIsNotNone(row.completed_at)

            # Answer final 4th sibling -> completion page appears
            last_html = self.client.get("/unit/konnektoren/exercise/16").get_data(as_text=True)
            last_ex = int(_extract_hidden_input(last_html, "question_exercise"))
            last_nr = int(_extract_hidden_input(last_html, "nr"))
            self.assertNotIn(last_ex, completed)

            final_html = self.client.post(
                "/check/konnektoren/exercise/16",
                data={"nr": str(last_nr), "question_exercise": str(last_ex), "answer": "Letzter Satz."},
                follow_redirects=True,
            ).get_data(as_text=True)

        self.assertIn("B1 Short Writing Mixed", final_html)
        self.assertIn("All questions have been successfully answered!", final_html)
        self.assertIn("Incorrect answers:", final_html)
        self.assertIn("Try using the connector properly.", final_html)
        self.assertIn('name="reset_pool" value="true"', final_html)

        # Reset pool clears all 4 exercises
        self.client.post("/reset/konnektoren/exercise/16", data={"reset_pool": "true"})
        with self.app.app_context():
            rows = UserExerciseState.query.filter_by(user_id=user_id, unit="konnektoren").all()
            self.assertEqual(rows, [])


if __name__ == "__main__":
    unittest.main()
