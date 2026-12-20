import html
import re
from typing import cast

from bs4 import BeautifulSoup
from flask import jsonify, redirect, request, session, url_for
from flask_login import current_user

from users.progress.exercise_state_cache import invalidate_user_exercise_states_cache
from users.progress.progress import update_progress_in_home_page
from users.questions.isolation_pool import get_active_isolation_pool
from users.users.models import UserExerciseState, db
from webapp.i18n import t
from webapp.logging.email_notifications import send_flag_email
from webapp.logging.logging import log_question_flagged

from . import routes_bp, safe_redirect_target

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
    """Clear progress for a specific unit exercise (or its active isolation pool) and stored feedback."""
    reset_pool = request.form.get("reset_pool") == "true"
    pool = get_active_isolation_pool(unit, exercise) if reset_pool else None
    exercises_to_reset = pool if pool else [int(exercise)]
    exercises_set = set(exercises_to_reset)

    if current_user.is_authenticated:
        rows = UserExerciseState.query.filter(
            UserExerciseState.user_id == current_user.id,
            UserExerciseState.unit == unit,
            UserExerciseState.exercise.in_(exercises_to_reset),
        ).all()
        if rows:
            for row in rows:
                db.session.delete(row)
            db.session.commit()
            invalidate_user_exercise_states_cache()

        update_progress_in_home_page(session, unit)
    else:
        unit_dict = session.get(unit, {})
        for ex_int in exercises_to_reset:
            unit_dict.pop(str(ex_int), None)
        session[unit] = unit_dict

        session["unfinished_exercise"] = [
            item
            for item in (session.get("unfinished_exercise") or [])
            if not (
                isinstance(item, (list, tuple))
                and len(item) == 2
                and item[0] == unit
                and int(item[1]) in exercises_set
            )
        ]

        last_unfinished = session.get("last_unfinished")
        if (
            isinstance(last_unfinished, dict)
            and last_unfinished.get("unit") == unit
            and last_unfinished.get("exercise") in exercises_set
        ):
            session.pop("last_unfinished", None)

        session.pop("feedback", None)
        session.modified = True

    next_url = request.form.get("next")
    guidance_bool = request.form.get("guidance") == "true"

    if next_url:
        fallback = url_for("routes.home")
        return redirect(safe_redirect_target(next_url, fallback))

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

    return redirect(safe_redirect_target(request.referrer, url_for("routes.home")))
