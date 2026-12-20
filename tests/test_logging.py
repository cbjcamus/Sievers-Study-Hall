"""Tests for CSV logging safety, formatting, tail-seek numbering, and log triggers."""

import csv
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

import pandas as pd

from data.data_processing.data_loading import load_data_exercise
from users.progress.register_update import register_progress
from users.users.models import db
from webapp.app_factory import create_app
from webapp.logging.logging import (
    _get_client_ip,
    format_entry,
    get_next_number,
    log_exercise_completed,
    log_new_signup,
    log_progress_deleted_from_session,
    log_prompt_usage,
    log_question_flagged,
)


class LoggingTests(unittest.TestCase):
    def setUp(self):
        self.tmpdir = tempfile.TemporaryDirectory()
        self.logs_dir = Path(self.tmpdir.name)
        self.app = create_app(
            database_uri="sqlite:///:memory:",
            secret_key="test-secret",
            generate_anki=False,
        )
        self.app.config["TESTING"] = True
        self.app.config["LOGS_DIR"] = str(self.logs_dir)
        self.client = self.app.test_client()

    def tearDown(self):
        with self.app.app_context():
            db.session.remove()
            db.drop_all()
        self.tmpdir.cleanup()

    def _read_csv_rows(self, filename: str) -> list[list[str]]:
        path = self.logs_dir / filename
        with open(path, encoding="utf-8", newline="") as fh:
            return list(csv.reader(fh, delimiter=";"))

    def test_all_five_loggers_write_valid_aligned_csv(self):
        with self.app.test_request_context(
            "/",
            headers={"X-Forwarded-For": "203.0.113.10, 10.0.0.1"},
        ):
            log_exercise_completed("genus", 1, 0.95, email="a@example.com")
            log_new_signup(SimpleNamespace(id=42, email="a@example.com"))
            log_question_flagged(
                "genus",
                1,
                feedback_message="Text with; semicolon<br>&nbsp;and \"quotes\"",
                user_answer="der; Haus",
                result="Incorrect",
                reason="Should be das;\nnot der",
                email="a@example.com",
                question_id=7,
            )
            log_progress_deleted_from_session("genus", 1)
            log_prompt_usage("fragen", 3, 400, 120, "Usage(total=520,\ncost=0.001)")

        for filename in [
            "exercise_completed.csv",
            "new_signups.csv",
            "question_flagged.csv",
            "progress_deleted_from_session.csv",
            "prompt_usage.csv",
        ]:
            rows = self._read_csv_rows(filename)
            self.assertEqual(len(rows), 2, f"{filename} should have header + 1 row")
            self.assertEqual(len(rows[0]), len(rows[1]), f"{filename} header/data column mismatch")
            self.assertEqual(rows[1][0], "1")
            # No leading/trailing spaces on headers
            self.assertTrue(all(h == h.strip() for h in rows[0]))

        # Verify pandas parses the semicolon-containing flagged row cleanly
        df_flagged = pd.read_csv(self.logs_dir / "question_flagged.csv", sep=";")
        self.assertEqual(len(df_flagged), 1)
        self.assertEqual(df_flagged.loc[0, "IP"], "203.0.113.10")
        self.assertEqual(df_flagged.loc[0, "reason"], "Should be das; not der")
        self.assertIn('Text with; semicolon and "quotes"', df_flagged.loc[0, "feedback_message"])

    def test_format_entry_and_client_ip_handle_none_safely(self):
        self.assertEqual(format_entry(None), "")
        self.assertEqual(format_entry("a<br/>b&nbsp;c\n\td"), "a b c d")

        with self.app.test_request_context("/", environ_base={"REMOTE_ADDR": None}):
            self.assertEqual(_get_client_ip(), "")

    def test_appending_to_legacy_file_without_trailing_newline_and_large_tail_seek(self):
        legacy_path = self.logs_dir / "new_signups.csv"
        # Simulate a large legacy file (> 8 KB) with no trailing newline
        lines = ["Nr; date; ID; email"]
        for i in range(1, 250):
            lines.append(f"{i}; 2026-01-01 00:00:00; {i}; user{i}@example.com")
        legacy_path.write_text("\n".join(lines), encoding="utf-8")
        self.assertGreater(legacy_path.stat().st_size, 8192)
        self.assertEqual(get_next_number(str(legacy_path)), 250)

        with self.app.test_request_context("/"):
            log_new_signup(SimpleNamespace(id=250, email="user250@example.com"))

        rows = self._read_csv_rows("new_signups.csv")
        self.assertEqual(len(rows), 251)
        self.assertEqual(rows[-1][0], "250")
        self.assertEqual(rows[-1][3], "user250@example.com")

    def test_testing_mode_without_logs_dir_does_not_write_to_repo_logs(self):
        isolated_app = create_app(
            database_uri="sqlite:///:memory:",
            secret_key="test-secret",
            generate_anki=False,
        )
        isolated_app.config["TESTING"] = True
        repo_signup_log = Path("logs/new_signups.csv")
        before_size = repo_signup_log.stat().st_size if repo_signup_log.exists() else None

        with isolated_app.test_request_context("/"):
            log_new_signup(SimpleNamespace(id=99999, email="should-not-write@example.com"))

        after_size = repo_signup_log.stat().st_size if repo_signup_log.exists() else None
        self.assertEqual(before_size, after_size)

    def test_exercise_completion_logs_once_even_without_feedback_session_key(self):
        nrs = [str(nr) for nr in load_data_exercise("genus", 1)["Nr"].tolist()]
        with self.client.session_transaction() as sess:
            sess["genus"] = {"1": {"progress": nrs, "falses": []}}
            sess.pop("feedback", None)

        # First visit finalizes and logs once even though session["feedback"] was absent.
        r1 = self.client.get("/unit/genus/exercise/1")
        self.assertEqual(r1.status_code, 200)
        rows = self._read_csv_rows("exercise_completed.csv")
        self.assertEqual(len(rows), 2)

        # Refreshing the completed page must NOT log a second time.
        r2 = self.client.get("/unit/genus/exercise/1")
        self.assertEqual(r2.status_code, 200)
        rows_after = self._read_csv_rows("exercise_completed.csv")
        self.assertEqual(len(rows_after), 2)

    def test_oversized_anonymous_session_evicts_oldest_unfinished_and_logs(self):
        with self.client.session_transaction() as sess, self.app.test_request_context():
            register_progress(sess, "genus", 1, "1")
            register_progress(sess, "genus", 2, "1")
            # Pad session over 3500 bytes so before_request triggers eviction.
            sess["padding"] = "x" * 3600

        resp = self.client.get("/")
        self.assertEqual(resp.status_code, 200)

        rows = self._read_csv_rows("progress_deleted_from_session.csv")
        self.assertEqual(len(rows), 2)
        self.assertEqual(rows[1][3], "genus")
        self.assertEqual(rows[1][4], "1")

        # Exercise 1 evicted, exercise 2 preserved!
        with self.client.session_transaction() as sess:
            self.assertNotIn("1", sess.get("genus", {}))
            self.assertIn("2", sess.get("genus", {}))

    def test_exercise_completed_logs_all_user_settings(self):
        self.client.post(
            "/api/settings",
            json={
                "special_characters_enabled": False,
                "instruction_page_enabled": False,
                "hide_options_word_order": True,
                "mix_isolation_exercises": True,
                "mix_short_writing_exercises": True,
            },
        )
        nrs = [str(nr) for nr in load_data_exercise("konnektoren", 1)["Nr"].tolist()]
        with self.client.session_transaction() as sess:
            sess["konnektoren"] = {"1": {"progress": nrs, "falses": []}}
            sess.pop("feedback", None)

        resp = self.client.get("/unit/konnektoren/exercise/1")
        self.assertEqual(resp.status_code, 200)

        df = pd.read_csv(self.logs_dir / "exercise_completed.csv", sep=";")
        self.assertEqual(len(df), 1)
        self.assertFalse(bool(df.loc[0, "special_characters_enabled"]))
        self.assertFalse(bool(df.loc[0, "instruction_page_enabled"]))
        self.assertTrue(bool(df.loc[0, "hide_options_word_order"]))
        self.assertTrue(bool(df.loc[0, "mix_isolation_exercises"]))
        self.assertTrue(bool(df.loc[0, "mix_short_writing_exercises"]))


if __name__ == "__main__":
    unittest.main()
