import html
import re
from typing import cast

from bs4 import BeautifulSoup
from flask import jsonify, redirect, request, session, url_for
from flask_login import current_user

from users.progress.exercise_state_cache import invalidate_user_exercise_states_cache
from users.progress.progress import update_progress_in_home_page
from users.users.models import UserExerciseState, db
from webapp.i18n import t
from webapp.logging.email_notifications import send_flag_email
from webapp.logging.logging import log_question_flagged

from . import routes_bp

session = cast(dict, session)


def clean_html(text):
    """Strip HTML tags and normalize whitespace for plain-text flag reports."""
    if not text:
        return text

    text = re.sub(r"<br\s*/?>", "\n", text, flags=re.IGNORECASE)
    text = BeautifulSoup(text, "html.parser").get_text()
    text = html.unescape(text).replace("\xa0", " ")
    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()


@routes_bp.route("/reset/<unit>/exercise/<int:exercise>", methods=["POST"])
def reset_exercise(unit, exercise):
    """Clear progress for a specific unit exercise and remove any stored feedback."""
    if current_user.is_authenticated:
        row = UserExerciseState.query.filter_by(
            user_id=current_user.id, unit=unit, exercise=int(exercise)
        ).first()
        if row:
            db.session.delete(row)
            db.session.commit()
            invalidate_user_exercise_states_cache()

        update_progress_in_home_page(session, unit)
    else:
        unit_dict = session.get(unit, {})
        unit_dict.pop(str(exercise), None)
        session[unit] = unit_dict

        if (unit, exercise) in session["unfinished_exercise"]:
            session["unfinished_exercise"].remove((unit, exercise))

        session.pop("feedback", None)
        session.modified = True

    next_url = request.form.get("next")
    guidance_bool = request.form.get("guidance") == "true"

    if next_url:
        return redirect(next_url)

    if guidance_bool:
        return redirect(url_for("routes.guidance", unit=unit, exercise=exercise))
    return redirect(url_for("routes.exercise_page", unit=unit, exercise=exercise))


@routes_bp.route("/unit/<unit>/exercise/<int:exercise>", methods=["POST"])
def flag_question(unit, exercise):
    feedback_message = request.args.get("feedback_message") or request.form.get("feedback_message")
    feedback_message = clean_html(feedback_message)
    user_answer = request.args.get("user_answer") or request.form.get("user_answer")
    result = request.args.get("result") or request.form.get("result")
    question_id = request.args.get("question_id") or request.form.get("question_id") or None
    reason = request.form.get("reason")

    email = current_user.email if current_user.is_authenticated else None
    log_question_flagged(
        unit,
        exercise,
        feedback_message,
        user_answer,
        result,
        reason,
        email=email,
        question_id=question_id,
    )
    send_flag_email(
        unit,
        exercise,
        feedback_message,
        user_answer,
        result,
        reason,
        email=email,
        question_id=question_id,
    )

    message = t("flag.success_message")

    if request.headers.get("X-Requested-With") == "XMLHttpRequest":
        return jsonify({"flagged": True, "message": message})

    return redirect(request.referrer or url_for("routes.home"))


@routes_bp.route("/set-feedback-toggle", methods=["POST"])
def set_feedback_toggle():
    data = request.get_json()
    session["feedback_enabled"] = data.get("feedback_enabled", False)
    return "", 204


@routes_bp.route("/get-feedback-toggle")
def get_feedback_toggle():
    enabled = session.get("feedback_enabled", False)
    return jsonify({"feedback_enabled": enabled})
