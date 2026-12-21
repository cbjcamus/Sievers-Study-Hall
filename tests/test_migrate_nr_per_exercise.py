"""Tests for per-exercise Nr assignment and the SQLite Nr data migration script."""

import json
import sqlite3
import tempfile
import unittest
from pathlib import Path

from data.data_processing.data_loading import load_data_exercise
from data.data_processing.paths import DATA_PATH, df_units
from data.data_processing.units import Unit
from scripts.migrate_nr_per_exercise import (
    build_nr_mapping,
    is_already_per_exercise_unpivoted,
    migrate_database,
)
from users.users.models import Bookmark, User, UserExerciseState, db
from webapp.app_factory import create_app


class PerExerciseNrAndMigrationTests(unittest.TestCase):
    def test_df_units_assigns_1_to_n_independently_per_exercise(self):
        # Every unit with an 'exercise' column must start each exercise at Nr=1..len(ex).
        for unit in Unit:
            df = df_units[unit]
            if "exercise" not in df.columns:
                # Unit.nomen has no exercise column -> falls back to 1..len(df)
                self.assertEqual(df["Nr"].tolist(), list(range(1, len(df) + 1)))
                continue

            for ex, group in df.groupby("exercise", sort=False):
                self.assertEqual(
                    group["Nr"].tolist(),
                    list(range(1, len(group) + 1)),
                    msg=f"{unit} exercise {ex} Nr does not start at 1..N",
                )

    def test_non_contiguous_exercise_mapping_handles_gaps_exactly(self):
        # praepositionen_artikel has non-contiguous rows for exercise 1
        mapping, skip = build_nr_mapping()
        ex1_map = mapping[("praepositionen_artikel", 1)]
        old_nrs = sorted(ex1_map.keys())
        # Verify exercise 1 really spans non-contiguous CSV rows
        self.assertGreater(old_nrs[-1] - old_nrs[0] + 1, len(old_nrs))
        # New Nrs must still be contiguous 1..len(ex1) in original CSV order
        self.assertEqual([ex1_map[o] for o in old_nrs], list(range(1, len(old_nrs) + 1)))

        # Unpivoted conjugation exercises are in skip_exercises and NOT in mapping
        self.assertTrue(is_already_per_exercise_unpivoted("praesens", 1))
        self.assertFalse(is_already_per_exercise_unpivoted("praesens", 17))
        self.assertTrue(is_already_per_exercise_unpivoted("praeteritum", 1))
        self.assertFalse(is_already_per_exercise_unpivoted("praeteritum", 2))
        self.assertIn(("imperativ", 2), skip)
        self.assertNotIn(("imperativ", 2), mapping)
        self.assertIn(("praesens", 17), mapping)
        self.assertIn(("praeteritum", 2), mapping)

    def test_migration_dry_run_apply_idempotency_and_edge_cases(self):
        mapping, _ = build_nr_mapping()

        # Pick concrete legacy global Nrs from real CSVs:
        # 1) Normal contiguous exercise > 1: praepositionen_verben ex 2
        pv_ex2_map = mapping[("praepositionen_verben", 2)]
        pv_old_1, pv_old_2 = sorted(pv_ex2_map.keys())[0], sorted(pv_ex2_map.keys())[2]

        # 2) Non-contiguous exercise: praepositionen_artikel ex 1 (take a row after the gap)
        pa_ex1_map = mapping[("praepositionen_artikel", 1)]
        pa_old_last = sorted(pa_ex1_map.keys())[-1]

        # 3) Writing exercise in a partially unpivoted unit: praesens ex 17
        pr_ex17_map = mapping[("praesens", 17)]
        pr17_old_first = sorted(pr_ex17_map.keys())[0]

        with tempfile.TemporaryDirectory() as tmpdir:
            db_path = Path(tmpdir) / "test.db"
            app = create_app(
                database_uri=f"sqlite:///{db_path}",
                secret_key="test-secret",
                generate_anki=False,
            )
            with app.app_context():
                user = User(email="migrate@example.com")
                user.set_password("password123")
                db.session.add(user)
                db.session.commit()

                # Row 1: regular exercise with correct_nrs, incorrect, and stale Nr (999999)
                st_regular = UserExerciseState(
                    user_id=user.id,
                    unit="praepositionen_verben",
                    exercise=2,
                    state={
                        "correct_nrs": [pv_old_1, 999999],
                        "incorrect": {
                            str(pv_old_2): {
                                "answer": "mit",
                                "translation": "",
                                "cefr_level": "",
                                "commentary": "",
                            },
                            "888888": {"answer": "stale"},
                        },
                        "score": 0.5,
                        "total_questions": len(pv_ex2_map),
                    },
                )
                # Row 2: non-contiguous exercise row after a gap
                st_non_contig = UserExerciseState(
                    user_id=user.id,
                    unit="praepositionen_artikel",
                    exercise=1,
                    state={"correct_nrs": [pa_old_last], "incorrect": {}},
                )
                # Row 3: unpivoted conjugation exercise (must NOT be touched!)
                st_unpivoted = UserExerciseState(
                    user_id=user.id,
                    unit="imperativ",
                    exercise=2,
                    state={"correct_nrs": [1, 9, 15], "incorrect": {"4": {"answer": "wrong"}}},
                )
                # Row 4: non-unpivoted writing exercise in praesens (MUST be migrated!)
                st_praesens_writing = UserExerciseState(
                    user_id=user.id,
                    unit="praesens",
                    exercise=17,
                    state={"correct_nrs": [pr17_old_first], "incorrect": {}},
                )
                # Row 5: retired/unknown unit (must be left untouched)
                st_unknown = UserExerciseState(
                    user_id=user.id,
                    unit="genus_goethe",
                    exercise=3,
                    state={"correct_nrs": [42], "incorrect": {}},
                )

                # Bookmarks: valid global qid, NULL qid, stale qid, unpivoted qid
                bm_valid = Bookmark(
                    user_id=user.id,
                    unit="praepositionen_verben",
                    exercise=2,
                    question_id=pv_old_2,
                    level="A1",
                    result="incorrect",
                    user_answer="mit",
                    feedback_message="fb",
                )
                bm_null = Bookmark(
                    user_id=user.id,
                    unit="praepositionen_verben",
                    exercise=2,
                    question_id=None,
                    level="A1",
                    result="incorrect",
                    user_answer="mit",
                    feedback_message="fb2",
                )
                bm_stale = Bookmark(
                    user_id=user.id,
                    unit="praepositionen_verben",
                    exercise=2,
                    question_id=999999,
                    level="A1",
                    result="incorrect",
                    user_answer="mit",
                    feedback_message="fb3",
                )
                bm_unpivoted = Bookmark(
                    user_id=user.id,
                    unit="imperativ",
                    exercise=2,
                    question_id=9,
                    level="A1",
                    result="incorrect",
                    user_answer="wrong",
                    feedback_message="fb4",
                )

                db.session.add_all(
                    [
                        st_regular,
                        st_non_contig,
                        st_unpivoted,
                        st_praesens_writing,
                        st_unknown,
                        bm_valid,
                        bm_null,
                        bm_stale,
                        bm_unpivoted,
                    ]
                )
                db.session.commit()
                ids = {
                    "regular": st_regular.id,
                    "non_contig": st_non_contig.id,
                    "unpivoted": st_unpivoted.id,
                    "praesens_w": st_praesens_writing.id,
                    "unknown": st_unknown.id,
                    "bm_valid": bm_valid.id,
                    "bm_null": bm_null.id,
                    "bm_stale": bm_stale.id,
                    "bm_unpivoted": bm_unpivoted.id,
                }
                db.session.remove()
                db.engine.dispose()

            # Dry run must NOT modify the database
            dry = migrate_database(db_path, apply=False, data_paths=DATA_PATH)
            self.assertFalse(dry.applied)
            self.assertEqual(dry.states_updated, 3)
            self.assertEqual(dry.states_skipped_unpivoted, 1)
            self.assertEqual(dry.states_skipped_unknown, 1)
            self.assertEqual(dry.dropped_stale_correct, 1)
            self.assertEqual(dry.dropped_stale_incorrect, 1)
            self.assertEqual(dry.bookmarks_updated, 1)
            self.assertEqual(dry.bookmarks_cleared_stale, 1)
            self.assertEqual(dry.bookmarks_skipped_unpivoted, 1)

            conn = sqlite3.connect(str(db_path))
            before_state = json.loads(
                conn.execute(
                    "SELECT state FROM user_exercise_state WHERE id = ?", (ids["regular"],)
                ).fetchone()[0]
            )
            conn.close()
            self.assertEqual(before_state["correct_nrs"], [pv_old_1, 999999])

            # Apply migration with backup
            applied = migrate_database(db_path, apply=True, backup=True, data_paths=DATA_PATH)
            self.assertTrue(applied.applied)
            self.assertIsNotNone(applied.backup_path)
            self.assertTrue(Path(applied.backup_path).is_file())

            conn = sqlite3.connect(str(db_path))
            cur = conn.cursor()

            reg = json.loads(
                cur.execute(
                    "SELECT state FROM user_exercise_state WHERE id = ?", (ids["regular"],)
                ).fetchone()[0]
            )
            self.assertEqual(reg["correct_nrs"], [pv_ex2_map[pv_old_1]])
            self.assertEqual(list(reg["incorrect"].keys()), [str(pv_ex2_map[pv_old_2])])
            self.assertEqual(reg["score"], 0.5)

            nc = json.loads(
                cur.execute(
                    "SELECT state FROM user_exercise_state WHERE id = ?", (ids["non_contig"],)
                ).fetchone()[0]
            )
            self.assertEqual(nc["correct_nrs"], [pa_ex1_map[pa_old_last]])
            # Verify the remapped Nr exists in load_data_exercise
            self.assertIn(
                nc["correct_nrs"][0],
                set(load_data_exercise("praepositionen_artikel", 1)["Nr"].astype(int)),
            )

            unp = json.loads(
                cur.execute(
                    "SELECT state FROM user_exercise_state WHERE id = ?", (ids["unpivoted"],)
                ).fetchone()[0]
            )
            self.assertEqual(unp["correct_nrs"], [1, 9, 15])
            self.assertEqual(list(unp["incorrect"].keys()), ["4"])

            prw = json.loads(
                cur.execute(
                    "SELECT state FROM user_exercise_state WHERE id = ?", (ids["praesens_w"],)
                ).fetchone()[0]
            )
            self.assertEqual(prw["correct_nrs"], [pr_ex17_map[pr17_old_first]])

            unk = json.loads(
                cur.execute(
                    "SELECT state FROM user_exercise_state WHERE id = ?", (ids["unknown"],)
                ).fetchone()[0]
            )
            self.assertEqual(unk["correct_nrs"], [42])

            self.assertEqual(
                cur.execute("SELECT question_id FROM bookmarks WHERE id = ?", (ids["bm_valid"],)).fetchone()[0],
                pv_ex2_map[pv_old_2],
            )
            self.assertIsNone(
                cur.execute("SELECT question_id FROM bookmarks WHERE id = ?", (ids["bm_null"],)).fetchone()[0]
            )
            self.assertIsNone(
                cur.execute("SELECT question_id FROM bookmarks WHERE id = ?", (ids["bm_stale"],)).fetchone()[0]
            )
            self.assertEqual(
                cur.execute("SELECT question_id FROM bookmarks WHERE id = ?", (ids["bm_unpivoted"],)).fetchone()[0],
                9,
            )
            conn.close()

            # Re-running without --force must refuse to double-migrate
            second = migrate_database(db_path, apply=True, backup=False, data_paths=DATA_PATH)
            self.assertFalse(second.applied)
            self.assertIsNotNone(second.already_migrated_at)


if __name__ == "__main__":
    unittest.main()
