"""Tests for the About page contact form and guidance contact links."""

import unittest
from unittest.mock import patch

from users.users.models import User, db
from webapp.app_factory import create_app
from webapp.extensions import mail
from webapp.routes import menu as menu_routes


class ContactFormTests(unittest.TestCase):
    def setUp(self):
        self.app = create_app(
            database_uri="sqlite:///:memory:",
            secret_key="test-secret",
            generate_anki=False,
        )
        self.app.config["TESTING"] = True
        self.app.config["MAIL_SUPPRESS_SEND"] = True
        self.app.config["MAIL_USERNAME"] = "site@example.com"
        mail.init_app(self.app)
        self.client = self.app.test_client()
        menu_routes._contact_submissions_by_ip.clear()

    def tearDown(self):
        with self.app.app_context():
            db.session.remove()
            db.drop_all()
        menu_routes._contact_submissions_by_ip.clear()

    def test_about_page_renders_contact_form_without_raw_email(self):
        for lang, expected_submit in [("en", "Send message"), ("fr", "Envoyer le message")]:
            resp = self.client.get(f"/about?lang={lang}")
            self.assertEqual(resp.status_code, 200)
            html = resp.get_data(as_text=True)
            self.assertNotIn("sieversstudyhall@gmail.com", html)
            self.assertIn("https://github.com/cbjcamus/Sievers-Study-Hall", html)
            self.assertLess(html.index("<h2>Contributions</h2>"), html.index('id="contact"'))
            self.assertIn('id="contact"', html)
            self.assertIn('name="email"', html)
            self.assertIn('name="message"', html)
            self.assertIn(expected_submit, html)

    def test_about_page_prefills_email_for_logged_in_user(self):
        with self.app.app_context():
            user = User(email="learner@example.com")
            user.set_password("secretpassword")
            db.session.add(user)
            db.session.commit()

        resp = self.client.post(
            "/signin",
            data={"email": "learner@example.com", "password": "secretpassword"},
        )
        self.assertEqual(resp.status_code, 302)

        about_resp = self.client.get("/about?lang=en")
        self.assertEqual(about_resp.status_code, 200)
        self.assertIn('value="learner@example.com"', about_resp.get_data(as_text=True))

    def test_contact_form_sends_email_and_sets_reply_to(self):
        with mail.record_messages() as outbox:
            resp = self.client.post(
                "/about?lang=en",
                data={
                    "email": "visitor@example.com",
                    "message": "Hello, great app!",
                    "website": "",
                },
                follow_redirects=False,
            )

        self.assertEqual(resp.status_code, 302)
        self.assertTrue(resp.headers["Location"].endswith("/about?lang=en#contact"))
        self.assertEqual(len(outbox), 1)

        sent = outbox[0]
        self.assertEqual(sent.recipients, ["site@example.com"])
        self.assertEqual(sent.reply_to, "visitor@example.com")
        self.assertIn("Hello, great app!", sent.body)
        self.assertIn("visitor@example.com", sent.body)

        follow_resp = self.client.get("/about?lang=en")
        self.assertIn("Thank you! Your message has been sent.", follow_resp.get_data(as_text=True))

    def test_contact_form_validation_requires_valid_email_and_message(self):
        with mail.record_messages() as outbox:
            # Missing email
            resp = self.client.post(
                "/about?lang=en",
                data={"email": "", "message": "Still here"},
            )
            self.assertEqual(resp.status_code, 400)
            html = resp.get_data(as_text=True)
            self.assertIn("Please enter your email address.", html)
            self.assertIn("Still here", html)

            # Invalid email (FR)
            resp = self.client.post(
                "/about?lang=fr",
                data={"email": "not-an-email", "message": "Bonjour"},
            )
            self.assertEqual(resp.status_code, 400)
            html = resp.get_data(as_text=True)
            self.assertIn("Veuillez saisir une adresse e-mail valide.", html)
            self.assertIn('value="not-an-email"', html)
            self.assertIn("Bonjour", html)

            # Missing message
            resp = self.client.post(
                "/about?lang=en",
                data={"email": "visitor@example.com", "message": "   "},
            )
            self.assertEqual(resp.status_code, 400)
            html = resp.get_data(as_text=True)
            self.assertIn("Please enter a message.", html)
            self.assertIn('value="visitor@example.com"', html)

            # Too-long message
            resp = self.client.post(
                "/about?lang=en",
                data={
                    "email": "visitor@example.com",
                    "message": "a" * (menu_routes.CONTACT_MESSAGE_MAX_LENGTH + 1),
                },
            )
            self.assertEqual(resp.status_code, 400)
            self.assertIn("Your message is too long", resp.get_data(as_text=True))

        self.assertEqual(outbox, [])

    def test_contact_form_honeypot_silently_drops_spam(self):
        with mail.record_messages() as outbox:
            resp = self.client.post(
                "/about?lang=en",
                data={
                    "email": "bot@spam.example",
                    "message": "Buy cheap watches",
                    "website": "https://spam.example",
                },
                follow_redirects=True,
            )

        self.assertEqual(resp.status_code, 200)
        self.assertIn("Thank you! Your message has been sent.", resp.get_data(as_text=True))
        self.assertEqual(outbox, [])

    def test_contact_form_rate_limits_repeated_submissions(self):
        with mail.record_messages() as outbox:
            for i in range(menu_routes.CONTACT_RATE_LIMIT_MAX_SUBMISSIONS):
                resp = self.client.post(
                    "/about?lang=en",
                    data={"email": f"user{i}@example.com", "message": f"Message {i}"},
                )
                self.assertEqual(resp.status_code, 302)

            blocked = self.client.post(
                "/about?lang=en",
                data={"email": "user@example.com", "message": "One too many"},
            )

        self.assertEqual(blocked.status_code, 429)
        self.assertIn("too many messages", blocked.get_data(as_text=True).lower())
        self.assertEqual(len(outbox), menu_routes.CONTACT_RATE_LIMIT_MAX_SUBMISSIONS)

    def test_contact_form_handles_mail_failure_gracefully(self):
        with patch.object(menu_routes, "send_contact_email", side_effect=RuntimeError("SMTP down")):
            resp = self.client.post(
                "/about?lang=en",
                data={"email": "visitor@example.com", "message": "Important note"},
            )
        self.assertEqual(resp.status_code, 500)
        html = resp.get_data(as_text=True)
        self.assertIn("Could not send your message right now.", html)
        self.assertIn('value="visitor@example.com"', html)
        self.assertIn("Important note", html)

    def test_guidance_and_exercise_pages_link_to_contact_form(self):
        for url in [
            "/guidance/unit/genus/exercise/1?lang=en",
            "/guidance/unit/genus/exercise/1?lang=fr",
            "/unit/genus/exercise/1?lang=en",
            "/unit/genus/exercise/1?lang=fr",
        ]:
            resp = self.client.get(url)
            self.assertEqual(resp.status_code, 200)
            html = resp.get_data(as_text=True)
            self.assertNotIn("sieversstudyhall@gmail.com", html)
            self.assertIn('href="/about#contact"', html)


if __name__ == "__main__":
    unittest.main()
