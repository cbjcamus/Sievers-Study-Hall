"""Tests for the Home page 'Continue where you left off' resume banner."""

import unittest
from datetime import datetime, timedelta, timezone

from users.progress.register_update import (
    register_incorrect_answer,
    register_progress,
    register_result,
)
from users.users.models import User, UserExerciseState, db
from webapp.app_factory import create_app


class ResumeBannerTests(unittest.TestCase):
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

    def _create_and_login_user(self, email="learner@example.com"):
        with self.app.app_context():
            user = User(email=email)
            user.set_password("secretpassword")
            db.session.add(user)
            db.session.commit()
            user_id = user.id

        resp = self.client.post(
            "/signin",
            data={"email": email, "password": "secretpassword"},
        )
        self.assertEqual(resp.status_code, 302)
        return user_id

    def test_home_hides_banner_when_no_unfinished_exercise(self):
        resp = self.client.get("/?lang=en")
        self.assertEqual(resp.status_code, 200)
        self.assertNotIn('id="resume-banner"', resp.get_data(as_text=True))

    def test_logged_in_user_sees_most_recent_unfinished_exercise(self):
        user_id = self._create_and_login_user()
        now = datetime.now(timezone.utc)

        with self.app.app_context():
            older = UserExerciseState(
                user_id=user_id,
                unit="genus",
                exercise=1,
                state={"correct_nrs": [1, 2], "incorrect": {}},
                updated_at=now - timedelta(hours=5),
            )
            newer = UserExerciseState(
                user_id=user_id,
                unit="genus",
                exercise=2,
                state={"correct_nrs": [1, 2, 3], "incorrect": {"4": "der"}},
                updated_at=now - timedelta(hours=1),
            )
            # Even newer, but already completed (both via score and completed_at) -> must be ignored.
            completed_via_score = UserExerciseState(
                user_id=user_id,
                unit="genus",
                exercise=3,
                state={"correct_nrs": [1], "score": 0.9},
                updated_at=now,
            )
            completed_via_ts = UserExerciseState(
                user_id=user_id,
                unit="genus",
                exercise=4,
                state={"correct_nrs": [1]},
                updated_at=now,
                completed_at=now,
            )
            db.session.add_all([older, newer, completed_via_score, completed_via_ts])
            db.session.commit()

        en_html = self.client.get("/?lang=en").get_data(as_text=True)
        self.assertIn('id="resume-banner"', en_html)
        self.assertIn("Continue where you left off", en_html)
        self.assertIn('href="/unit/genus/exercise/2"', en_html)
        self.assertIn("Exercise 2", en_html)
        self.assertIn("3/", en_html)

        fr_html = self.client.get("/?lang=fr").get_data(as_text=True)
        self.assertIn("Reprendre là où vous vous êtes arrêté", fr_html)
        self.assertIn("Continuer", fr_html)
        self.assertIn('href="/unit/genus/exercise/2"', fr_html)

        # Banner must NOT appear on other pages.
        about_html = self.client.get("/about?lang=en").get_data(as_text=True)
        self.assertNotIn('id="resume-banner"', about_html)

    def test_logged_in_user_resetting_exercise_clears_banner(self):
        user_id = self._create_and_login_user()
        with self.app.app_context():
            row = UserExerciseState(
                user_id=user_id,
                unit="genus",
                exercise=1,
                state={"correct_nrs": [1], "incorrect": {}},
                updated_at=datetime.now(timezone.utc),
            )
            db.session.add(row)
            db.session.commit()

        self.assertIn('id="resume-banner"', self.client.get("/").get_data(as_text=True))

        reset_resp = self.client.post("/reset/genus/exercise/1")
        self.assertEqual(reset_resp.status_code, 302)

        self.assertNotIn('id="resume-banner"', self.client.get("/").get_data(as_text=True))

    def test_anonymous_user_tracks_most_recent_and_clears_on_complete_or_reset(self):
        with self.client.session_transaction() as sess, self.app.test_request_context():
            register_progress(sess, "genus", 1, 1)
            register_incorrect_answer(sess, "genus", 2, 1, "der")

        html = self.client.get("/?lang=en").get_data(as_text=True)
        self.assertIn('id="resume-banner"', html)
        self.assertIn('href="/unit/genus/exercise/2"', html)

        # Resetting exercise 2 falls back to unfinished exercise 1.
        self.client.post("/reset/genus/exercise/2")
        html_after_reset = self.client.get("/?lang=en").get_data(as_text=True)
        self.assertIn('id="resume-banner"', html_after_reset)
        self.assertIn('href="/unit/genus/exercise/1"', html_after_reset)

        # Completing exercise 1 removes the banner completely.
        with self.client.session_transaction() as sess, self.app.test_request_context():
            register_result(sess, "genus", 1, feedback=None)

        html_after_complete = self.client.get("/?lang=en").get_data(as_text=True)
        self.assertNotIn('id="resume-banner"', html_after_complete)

    def test_anonymous_fallback_without_last_unfinished_key(self):
        with self.client.session_transaction() as sess:
            sess["genus"] = {"1": {"progress": [1, 2]}}

        html = self.client.get("/?lang=en").get_data(as_text=True)
        self.assertIn('id="resume-banner"', html)
        self.assertIn('href="/unit/genus/exercise/1"', html)


if __name__ == "__main__":
    unittest.main()
