"""Tests for Batch 1 bug fixes and security hardening."""

import os
import time
import unittest
from unittest.mock import patch

from users.questions.prompting import get_response_from_prompt
from users.users.models import Bookmark, User, UserExerciseState, UserSettings, db
from webapp.app_factory import create_app
from webapp.routes.authorization import generate_reset_token, verify_reset_token
from webapp.routes.bookmarks import sanitize_feedback_html


class SecurityAndBugfixTests(unittest.TestCase):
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

    def _create_and_login_user(self, email="user@example.com", password="password123"):
        with self.app.app_context():
            user = User(email=email)
            user.set_password(password)
            db.session.add(user)
            db.session.commit()
            user_id = user.id

        resp = self.client.post("/signin", data={"email": email, "password": password})
        self.assertEqual(resp.status_code, 302)
        return user_id

    def test_model_timestamp_defaults_are_callable_not_frozen(self):
        with self.app.app_context():
            user = User(email="ts@example.com")
            user.set_password("password123")
            db.session.add(user)
            db.session.commit()

            b1 = Bookmark(
                user_id=user.id,
                unit="genus",
                exercise=1,
                level="A1",
                result="correct",
                feedback_message="ok",
            )
            s1 = UserExerciseState(user_id=user.id, unit="genus", exercise=1, state={})
            db.session.add_all([b1, s1])
            db.session.commit()

            time.sleep(0.02)

            b2 = Bookmark(
                user_id=user.id,
                unit="genus",
                exercise=2,
                level="A1",
                result="correct",
                feedback_message="ok2",
            )
            s2 = UserExerciseState(user_id=user.id, unit="genus", exercise=2, state={})
            db.session.add_all([b2, s2])
            db.session.commit()

            self.assertGreater(b2.created_at, b1.created_at)
            self.assertGreater(s2.updated_at, s1.updated_at)

    def test_bookmark_toggle_requires_auth_and_validates_payload(self):
        # Anonymous AJAX -> 401
        resp_ajax = self.client.post(
            "/bookmark/toggle",
            data={"unit": "genus", "exercise": "1"},
            headers={"X-Requested-With": "XMLHttpRequest"},
        )
        self.assertEqual(resp_ajax.status_code, 401)

        # Anonymous non-AJAX -> redirect to signin
        resp_form = self.client.post("/bookmark/toggle", data={"unit": "genus", "exercise": "1"})
        self.assertEqual(resp_form.status_code, 302)
        self.assertIn("/signin", resp_form.headers["Location"])

        # Authenticated malformed payload -> 400
        self._create_and_login_user()
        bad = self.client.post(
            "/bookmark/toggle",
            data={"unit": "genus", "exercise": "not-an-int", "result": "correct", "feedback_message": "hi"},
            headers={"X-Requested-With": "XMLHttpRequest"},
        )
        self.assertEqual(bad.status_code, 400)

        bad_id = self.client.post(
            "/bookmark/toggle",
            data={"bookmark_id": "abc"},
            headers={"X-Requested-With": "XMLHttpRequest"},
        )
        self.assertEqual(bad_id.status_code, 400)

    def test_bookmark_sanitizes_xss_and_renders_bookmarks_page(self):
        self._create_and_login_user()

        raw_html = (
            '<b>Great</b> <script>alert(1)</script>'
            '<img src=x onerror=alert(2)>'
            '<a href="javascript:alert(3)">bad</a> '
            '<a href="https://en.wiktionary.org/wiki/Haus#German" target="_blank" onclick="evil()">Haus</a>'
        )
        cleaned = sanitize_feedback_html(raw_html)
        self.assertNotIn("<script", cleaned)
        self.assertNotIn("onerror", cleaned)
        self.assertNotIn("javascript:", cleaned)
        self.assertNotIn("onclick", cleaned)
        self.assertIn("<b>Great</b>", cleaned)
        self.assertIn('href="https://en.wiktionary.org/wiki/Haus#German"', cleaned)
        self.assertIn('rel="noopener noreferrer"', cleaned)

        resp = self.client.post(
            "/bookmark/toggle",
            data={
                "unit": "genus",
                "exercise": "1",
                "level": "A1",
                "result": "incorrect",
                "user_answer": "der Haus",
                "feedback_message": raw_html,
            },
            headers={"X-Requested-With": "XMLHttpRequest"},
        )
        self.assertEqual(resp.status_code, 200)
        self.assertTrue(resp.get_json()["bookmarked"])

        page = self.client.get("/bookmarks")
        self.assertEqual(page.status_code, 200)
        html = page.get_data(as_text=True)
        self.assertNotIn("alert(1)", html)
        self.assertNotIn("alert(2)", html)
        self.assertNotIn("javascript:", html)
        self.assertIn("https://en.wiktionary.org/wiki/Haus#German", html)

    def test_settings_api_validates_types_and_creates_row(self):
        user_id = self._create_and_login_user()
        with self.app.app_context():
            UserSettings.query.filter_by(user_id=user_id).delete()
            db.session.commit()

        resp = self.client.post(
            "/api/settings",
            json={
                "theme": "day",
                "feedback_enabled": "not-a-bool",
                "special_characters_enabled": False,
                "unknown_key": "ignored",
            },
        )
        self.assertEqual(resp.status_code, 200)
        payload = resp.get_json()
        self.assertEqual(payload["theme"], "day")
        self.assertTrue(payload["feedback_enabled"])  # invalid string ignored
        self.assertFalse(payload["special_characters_enabled"])

    def test_open_redirects_are_blocked(self):
        with self.app.app_context():
            user = User(email="redir@example.com")
            user.set_password("password123")
            db.session.add(user)
            db.session.commit()

        # External ?next= on /signin
        resp = self.client.post(
            "/signin?next=https://evil.example/phish",
            data={"email": "redir@example.com", "password": "password123"},
        )
        self.assertEqual(resp.status_code, 302)
        self.assertEqual(resp.headers["Location"], "/")

        # Protocol-relative next on /reset
        resp_reset = self.client.post(
            "/reset/genus/exercise/1",
            data={"next": "//evil.example/phish"},
        )
        self.assertEqual(resp_reset.status_code, 302)
        self.assertEqual(resp_reset.headers["Location"], "/")

        # External Referer on /lang/fr
        resp_lang = self.client.get(
            "/lang/fr",
            headers={"Referer": "https://evil.example/steal"},
        )
        self.assertEqual(resp_lang.status_code, 302)
        self.assertEqual(resp_lang.headers["Location"], "/?lang=fr")

        # Legitimate internal next path is preserved
        resp_safe = self.client.post(
            "/reset/genus/exercise/1",
            data={"next": "/progress"},
        )
        self.assertEqual(resp_safe.status_code, 302)
        self.assertEqual(resp_safe.headers["Location"], "/progress")

    def test_password_reset_token_is_single_use(self):
        with self.app.app_context():
            user = User(email="reset@example.com")
            user.set_password("oldpassword1")
            db.session.add(user)
            db.session.commit()

            token = generate_reset_token(user)
            self.assertIsNotNone(verify_reset_token(token))

        # Use token to reset password
        resp = self.client.post(
            f"/reset-password/{token}",
            data={"password": "newpassword2", "password2": "newpassword2"},
        )
        self.assertEqual(resp.status_code, 302)

        # Replaying the same token must fail
        with self.app.app_context():
            self.assertIsNone(verify_reset_token(token))

    def test_cookie_security_flags(self):
        prod_like = create_app(
            database_uri="sqlite:///:memory:",
            secret_key="test-secret",
            generate_anki=False,
            secure_cookies=True,
        )
        self.assertTrue(prod_like.config["SESSION_COOKIE_HTTPONLY"])
        self.assertEqual(prod_like.config["SESSION_COOKIE_SAMESITE"], "Lax")
        self.assertTrue(prod_like.config["SESSION_COOKIE_SECURE"])
        self.assertTrue(prod_like.config["REMEMBER_COOKIE_SECURE"])

    def test_prompting_returns_none_when_hf_token_missing(self):
        with self.app.app_context(), patch.dict(os.environ, {}, clear=False):
            os.environ.pop("HF_TOKEN", None)
            result = get_response_from_prompt("genus", 1, "test prompt")
            self.assertIsNone(result)


if __name__ == "__main__":
    unittest.main()
