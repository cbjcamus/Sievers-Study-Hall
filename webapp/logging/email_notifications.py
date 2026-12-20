from flask import current_app
from flask_mail import Message

from webapp.extensions import mail
from webapp.i18n import t


def send_flag_email(
    unit,
    exercise,
    feedback_message,
    user_answer,
    result,
    reason,
    email=None,
    question_id=None,
):
    """Send a flagged-question notification email to the site mailbox."""
    msg = Message(
        subject=f"Question flagged: {unit} / Exercise {exercise}",
        sender=current_app.config["MAIL_USERNAME"],
        recipients=[current_app.config["MAIL_USERNAME"]],
    )

    msg.body = f"""
A question has been flagged for review.

Unit: {unit}
Exercise: {exercise}
Question ID: {question_id if question_id is not None else 'N/A'}
User email: {email or 'Anonymous'}

Feedback message: {feedback_message}
User answer: {user_answer}
Result: {result}
Reason: {reason}
"""

    mail.send(msg)


def send_password_reset_email(to_email, reset_url):
    """Send a password reset link to the given user email."""
    sender = current_app.config["MAIL_USERNAME"]
    msg = Message(
        subject=t("email.reset_subject"),
        sender=sender,
        recipients=[to_email],
    )
    msg.body = t("email.reset_body", reset_url=reset_url)
    mail.send(msg)


def send_contact_email(
    sender_email: str,
    message: str,
    *,
    language: str | None = None,
    account_email: str | None = None,
):
    """Send a contact-form submission to the site mailbox with Reply-To set to the sender."""
    safe_sender_email = sender_email.replace("\r", "").replace("\n", "").strip()
    recipient = current_app.config["MAIL_USERNAME"]
    msg = Message(
        subject=f"Contact form message from {safe_sender_email}",
        sender=recipient,
        recipients=[recipient],
        reply_to=safe_sender_email,
    )
    msg.body = (
        "A new message was sent via the Sievers Study Hall contact form.\n\n"
        f"From: {safe_sender_email}\n"
        f"Account email: {account_email or 'Not signed in'}\n"
        f"Language: {language or 'unknown'}\n\n"
        f"Message:\n{message}\n"
    )
    mail.send(msg)
