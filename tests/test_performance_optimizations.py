"""Tests for Batch 2 performance optimizations (SQL query counts & idempotency)."""

import unittest
from contextlib import contextmanager
from datetime import datetime, timedelta, timezone

from sqlalchemy import event

from users.users.models import (
    User,
    UserExerciseState,
    UserSettings,
    UserUnitHomeProgress,
    db,
)
from users.users.settings import (
    are_special_characters_enabled,
    get_filename_empty_bookmark,
    get_filename_flag,
    get_filename_full_bookmark,
    get_theme,
    is_feedback_enabled,
)
from webapp.app_factory import create_app


class PerformanceOptimizationTests(unittest.TestCase):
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

    def _create_and_login_user(self, email="perf@example.com", password="password123"):
        with self.app.app_context():
            user = User(email=email)
            user.set_password(password)
            db.session.add(user)
            db.session.commit()
            user_id = user.id

        resp = self.client.post("/signin", data={"email": email, "password": password})
        self.assertEqual(resp.status_code, 302)
        return user_id

    @contextmanager
    def _capture_sql(self):
        statements = []

        def before_cursor_execute(conn, cursor, statement, parameters, context, executemany):
            statements.append(statement.strip())

        with self.app.app_context():
            engine = db.engine
            event.listen(engine, "before_cursor_execute", before_cursor_execute)
            try:
                yield statements
            finally:
                event.remove(engine, "before_cursor_execute", before_cursor_execute)

    def test_home_page_loads_unit_progress_in_single_query(self):
        user_id = self._create_and_login_user()
        with self.app.app_context():
            db.session.add(UserUnitHomeProgress(user_id=user_id, unit="genus", completed_exercises=3))
            db.session.commit()

        with self._capture_sql() as sql:
            resp = self.client.get("/")

        self.assertEqual(resp.status_code, 200)
        home_progress_selects = [
            s for s in sql if "user_unit_home_progress" in s.lower() and s.upper().startswith("SELECT")
        ]
        self.assertEqual(len(home_progress_selects), 1)
        self.assertIn("3/", resp.get_data(as_text=True))

    def test_user_settings_cached_per_request_even_when_row_missing(self):
        user_id = self._create_and_login_user()
        with self.app.app_context():
            UserSettings.query.filter_by(user_id=user_id).delete()
            db.session.commit()

        from flask_login import login_user

        with self._capture_sql() as sql, self.app.test_request_context():
            user = db.session.get(User, user_id)
            login_user(user)
            get_theme()
            is_feedback_enabled()
            are_special_characters_enabled()
            get_filename_empty_bookmark()
            get_filename_full_bookmark()
            get_filename_flag()

        settings_selects = [
            s for s in sql if "user_settings" in s.lower() and s.upper().startswith("SELECT")
        ]
        self.assertEqual(len(settings_selects), 1)

    def test_exercise_page_queries_user_exercise_state_once(self):
        self._create_and_login_user()

        with self._capture_sql() as sql:
            resp = self.client.get("/unit/genus/exercise/1")

        self.assertEqual(resp.status_code, 200)
        state_selects = [
            s for s in sql if "user_exercise_state" in s.lower() and s.upper().startswith("SELECT")
        ]
        self.assertEqual(len(state_selects), 1)

    def test_revisiting_completed_exercise_skips_db_writes(self):
        user_id = self._create_and_login_user()
        original_completed_at = datetime.now(timezone.utc) - timedelta(days=2)

        with self.app.app_context():
            row = UserExerciseState(
                user_id=user_id,
                unit="genus",
                exercise=1,
                state={"correct_nrs": [1], "incorrect": {}, "score": 0.9, "total_questions": 1},
                updated_at=original_completed_at,
                completed_at=original_completed_at,
            )
            db.session.add(row)
            db.session.commit()

        with self._capture_sql() as sql:
            resp = self.client.get("/unit/genus/exercise/1")

        self.assertEqual(resp.status_code, 200)
        writes = [
            s
            for s in sql
            if s.upper().startswith(("INSERT", "UPDATE", "DELETE"))
        ]
        self.assertEqual(writes, [])

        with self.app.app_context():
            refreshed = UserExerciseState.query.filter_by(user_id=user_id, unit="genus", exercise=1).first()
            # SQLite stores naive datetimes; compare without tzinfo.
            self.assertEqual(refreshed.completed_at, original_completed_at.replace(tzinfo=None))


if __name__ == "__main__":
    unittest.main()
