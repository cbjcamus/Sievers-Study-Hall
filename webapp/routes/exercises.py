from typing import cast

from flask import (
    abort,
    redirect,
    render_template,
    request,
    session,
    url_for,
)
from flask_login import current_user

from data.content.unit.unit_content_by_language import UNIT_NAME
from data.content.unit.unit_url_path import UNIT_URL_PATH
from data.data_processing.data_loading import load_question_text
from data.data_processing.exercises import (
    does_unit_exercise_exist,
    get_level_from_exercise,
    is_exercise_input,
    is_exercise_word_order,
    is_exercise_writing,
)
from data.data_processing.proverbs import get_text_proverb
from data.data_processing.total_questions import total_question_exercises
from data.data_processing.units import units
from users.progress.is_exercise_finished import is_exercise_finished
from users.progress.progress import compute_answered_questions
from users.progress.register_update import register_incorrect_answer, register_progress
from users.questions.content_format import (
    format_correction,
    format_feedback,
    format_guidance,
    format_hint,
    format_instruction,
    format_options_word_order,
    format_prompt,
    format_question,
)
from users.questions.normalization import get_correct_answer, is_user_answer_correct
from users.questions.pick_a_question import pick_a_question
from users.questions.prompting import get_response_from_prompt
from users.session.session_init import init_session_key
from users.session.session_update import read_feedback, update_session_dictionary
from users.users.settings import (
    are_options_in_word_order_exercises_hidden,
    get_filename_empty_bookmark,
    get_filename_flag,
    get_filename_full_bookmark,
    is_feedback_enabled,
    is_instruction_page_enabled,
)
from webapp.i18n import get_language, t
from webapp.logging.logging import log_prompt_usage

from . import routes_bp
from .exercise_completed import render_exercise_completed_template

session = cast(dict, session)

REMOVED_UNIT_REDIRECTS = {
    "genus_routledge": "genus",
    "genus_goethe": "genus",
    "artikel_genus": "genus",
    "praeteritum_partizip_II": "partizip_II",
    "praepositionen_grammatik": "praepositionen",
}


def resolve_unit_redirect(unit):
    new_unit = REMOVED_UNIT_REDIRECTS.get(unit)

    if new_unit:
        return redirect(url_for("routes.dynamic_route_" + new_unit), code=301)

    return None


def _guard_exercise_request(unit, exercise, *, check_existence=True):
    """Validate unit/exercise and return (early_response, language)."""
    redirected = resolve_unit_redirect(unit)
    if redirected:
        return redirected, None

    if unit not in units:
        return redirect(url_for("routes.home"), code=302), None

    if check_existence and not does_unit_exercise_exist(unit, exercise):
        abort(404)

    language = get_language(request, session)

    if is_exercise_finished(session, unit, exercise):
        return render_exercise_completed_template(session, unit, exercise, language), None

    return None, language


@routes_bp.route("/guidance/unit/<unit>/exercise/<int:exercise>")
def guidance(unit, exercise):
    early_response, language = _guard_exercise_request(unit, exercise, check_existence=False)
    if early_response:
        return early_response

    update_session_dictionary(session, "current_exercise", "unit", unit)
    update_session_dictionary(session, "current_exercise", "exercise", exercise)

    guidance_text = format_guidance(unit, exercise, language)

    if guidance_text and is_instruction_page_enabled():
        return render_template(
            "exercise/guidance.html",
            unit=unit,
            exercise=exercise,
            guidance=guidance_text,
            unit_url_path=UNIT_URL_PATH,
            unit_name=UNIT_NAME[language][unit],
            answered_questions=compute_answered_questions(session, unit, exercise=exercise),
            total_questions=total_question_exercises[unit][exercise],
        )

    return redirect(url_for("routes.exercise_page", unit=unit, exercise=exercise))


@routes_bp.route("/unit/<unit>/exercise/<int:exercise>")
def exercise_page(unit, exercise):
    early_response, language = _guard_exercise_request(unit, exercise)
    if early_response:
        return early_response

    formated_instruction = format_instruction(unit, exercise, language)

    question_id = pick_a_question(session, unit, exercise)
    formated_question_text = format_question(unit, exercise, language, question_id)

    correct_answer = get_correct_answer(unit, exercise, question_id, language)

    result, user_answer, previous_question_id, translation, cefr_level, commentary = read_feedback(session)

    feedback_message = format_feedback(
        unit, exercise, language, previous_question_id, user_answer, translation, cefr_level, commentary
    )
    previous_question = load_question_text(unit, exercise, previous_question_id)
    correction = format_correction(unit, exercise, language, result, user_answer, previous_question)

    hint = format_hint(unit, exercise, language, question_id)
    guidance_popup = format_guidance(unit, exercise, language)
    proverb = get_text_proverb(language)
    is_feedback_box = not is_feedback_enabled()

    exercise_is_input = is_exercise_input(unit, exercise)
    exercise_is_word_order = is_exercise_word_order(unit, exercise)
    exercise_is_writing = is_exercise_writing(unit, exercise)

    word_order_words = format_options_word_order(unit, exercise, question_id)
    level_exercise = get_level_from_exercise(unit, exercise)

    return render_template(
        "exercise/exercise.html",
        unit=unit,
        exercise=exercise,
        instruction_text=formated_instruction,
        question_text=formated_question_text,
        correct_answer=correct_answer,
        exercise_is_input=exercise_is_input,
        exercise_is_word_order=exercise_is_word_order,
        exercise_is_writing=exercise_is_writing,
        options_in_word_order_exercises_hidden=are_options_in_word_order_exercises_hidden(),
        word_order_words=word_order_words,
        nr=question_id,
        previous_question_id=previous_question_id,
        result=result,
        feedback_message=feedback_message,
        user_answer=user_answer,
        unit_url_path=UNIT_URL_PATH,
        unit_name=UNIT_NAME[language][unit],
        answered_questions=compute_answered_questions(session, unit, exercise=exercise),
        total_questions=total_question_exercises[unit][exercise],
        proverb=proverb,
        is_feedback_box=is_feedback_box,
        hint=hint,
        guidance=guidance_popup,
        correction=correction,
        level_exercise=level_exercise,
        current_user=current_user,
        icon_full=get_filename_full_bookmark(),
        icon_empty=get_filename_empty_bookmark(),
        icon_flag=get_filename_flag(),
    )


@routes_bp.route("/check/<unit>/exercise/<int:exercise>", methods=["POST", "GET"])
def check_answer(unit, exercise):
    language = get_language(request, session)

    init_session_key(session, unit, exercise, "progress")
    init_session_key(session, unit, exercise, "falses")

    if request.method == "GET":
        return redirect(url_for("routes.exercise_page", unit=unit, exercise=exercise))

    user_answer = request.form.get("answer", "")
    question_id = request.form.get("nr")

    if question_id is None or not question_id.isdecimal():
        abort(400, description=t("errors.invalid_question_id"))

    if is_exercise_writing(unit, exercise):
        prompt = format_prompt(unit, exercise, language, question_id, user_answer)
        response = get_response_from_prompt(unit, exercise, prompt, on_usage=log_prompt_usage)

        if not isinstance(response, dict):
            abort(503, description=t("errors.correction_unavailable"))

        is_answer_correct = response["inquiry_correct"] == "yes" and response["meaning_coherent"] == "yes"

        translation = response.get("translation", "")
        cefr_level = response.get("cefr_level", "")
        commentary = response.get("commentary", "")

        update_session_dictionary(session, "feedback", "translation", translation)
        update_session_dictionary(session, "feedback", "cefr_level", cefr_level)
        update_session_dictionary(session, "feedback", "commentary", commentary)
    else:
        is_answer_correct = is_user_answer_correct(unit, exercise, question_id, user_answer, language)

    result = "correct" if is_answer_correct else "incorrect"

    if is_answer_correct:
        register_progress(session, unit, exercise, question_id)
    elif question_id not in session[unit][str(exercise)]["falses"]:
        if is_exercise_writing(unit, exercise):
            register_incorrect_answer(
                session,
                unit,
                exercise,
                question_id,
                user_answer,
                translation=translation,
                cefr_level=cefr_level,
                commentary=commentary,
            )
        else:
            register_incorrect_answer(session, unit, exercise, question_id, user_answer)

    session.modified = True

    update_session_dictionary(session, "feedback", "result", result)
    update_session_dictionary(session, "feedback", "user_answer", user_answer)
    update_session_dictionary(session, "feedback", "previous_question_id", question_id)
    update_session_dictionary(session, "current_exercise", "question_id", question_id)

    if is_feedback_enabled() or is_exercise_writing(unit, exercise):
        route = "routes.feedback_page"
    else:
        route = "routes.exercise_page"

    return redirect(url_for(route, unit=unit, exercise=exercise))


@routes_bp.route("/feedback/unit/<unit>/exercise/<int:exercise>")
def feedback_page(unit, exercise):
    early_response, language = _guard_exercise_request(unit, exercise)
    if early_response:
        return early_response

    current_exercise = session.get("current_exercise")

    if (
        not current_exercise
        or current_exercise.get("unit") != unit
        or int(current_exercise.get("exercise")) != int(exercise)
    ):
        return redirect(url_for("routes.exercise_page", unit=unit, exercise=exercise))

    question_id = current_exercise.get("question_id")

    formated_instruction = format_instruction(unit, exercise, language)
    formated_question_text = format_question(unit, exercise, language, question_id)

    result, user_answer, previous_question_id, translation, cefr_level, commentary = read_feedback(session)

    feedback_message = format_feedback(
        unit, exercise, language, question_id, user_answer, translation, cefr_level, commentary
    )
    previous_question = format_question(unit, exercise, language, question_id)
    correction = format_correction(unit, exercise, language, result, user_answer, previous_question)

    guidance_popup = format_guidance(unit, exercise, language)
    proverb = get_text_proverb(language)
    is_feedback_box = True

    exercise_is_input = is_exercise_input(unit, exercise)
    exercise_is_writing = is_exercise_writing(unit, exercise)

    return render_template(
        "exercise/feedback.html",
        unit=unit,
        exercise=exercise,
        question_text=formated_question_text,
        instruction_text=formated_instruction,
        nr=question_id,
        previous_question_id=previous_question_id,
        result=result,
        feedback_message=feedback_message,
        user_answer=user_answer,
        unit_url_path=UNIT_URL_PATH,
        unit_name=UNIT_NAME[language][unit],
        answered_questions=compute_answered_questions(session, unit, exercise=exercise),
        total_questions=total_question_exercises[unit][exercise],
        proverb=proverb,
        guidance=guidance_popup,
        is_feedback_box=is_feedback_box,
        correction=correction,
        icon_full=get_filename_full_bookmark(),
        icon_empty=get_filename_empty_bookmark(),
        icon_flag=get_filename_flag(),
        exercise_is_input=exercise_is_input,
        exercise_is_writing=exercise_is_writing,
    )
