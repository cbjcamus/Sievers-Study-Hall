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
from users.questions.isolation_pool import (
    compute_pool_question_counts,
    get_active_isolation_pool,
    get_mixed_title_key,
    is_isolation_pool_finished,
    pick_pooled_isolation_question,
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
from .exercise_completed import (
    finalize_exercise_completion,
    render_exercise_completed_template,
)

session = cast(dict, session)

REMOVED_UNIT_REDIRECTS = {
    "genus_routledge": "genus",
    "genus_goethe": "genus",
    "artikel_genus": "genus",
    "praeteritum_partizip_II": "partizip_II",
    "praepositionen_grammatik": "praepositionen",
}


def resolve_unit_redirect(unit):
    """Return a 301 redirect response if `unit` is a retired slug in REMOVED_UNIT_REDIRECTS, else None."""
    new_unit = REMOVED_UNIT_REDIRECTS.get(unit)

    if new_unit:
        return redirect(url_for("routes.dynamic_route_" + new_unit), code=301)

    return None


def _guard_exercise_request(unit, exercise, *, check_existence=True):
    """Validate unit/exercise and return (early_response, language, isolation_pool)."""
    redirected = resolve_unit_redirect(unit)
    if redirected:
        return redirected, None, None

    if unit not in units:
        return redirect(url_for("routes.home"), code=302), None, None

    if check_existence and not does_unit_exercise_exist(unit, exercise):
        abort(404)

    language = get_language(request, session)
    isolation_pool = get_active_isolation_pool(unit, exercise)

    if isolation_pool:
        if is_isolation_pool_finished(session, unit, isolation_pool):
            return (
                render_exercise_completed_template(
                    session, unit, exercise, language, isolation_pool=isolation_pool
                ),
                None,
                None,
            )
    elif is_exercise_finished(session, unit, exercise):
        return render_exercise_completed_template(session, unit, exercise, language), None, None

    return None, language, isolation_pool


@routes_bp.route("/guidance/unit/<unit>/exercise/<int:exercise>")
def guidance(unit, exercise):
    """Show the pre-exercise guidance page if guidance exists and instruction pages are enabled, else redirect to `exercise_page`.

    Side effect: updates `session['current_exercise']` with the requested unit and exercise.
    """
    early_response, language, isolation_pool = _guard_exercise_request(unit, exercise, check_existence=False)
    if early_response:
        return early_response

    update_session_dictionary(session, "current_exercise", "unit", unit)
    update_session_dictionary(session, "current_exercise", "exercise", exercise)

    guidance_text = format_guidance(unit, exercise, language)
    is_isolation_mixed = bool(isolation_pool)
    level_exercise = get_level_from_exercise(unit, exercise)

    if is_isolation_mixed:
        answered_questions, total_questions = compute_pool_question_counts(session, unit, isolation_pool)
    else:
        answered_questions = compute_answered_questions(session, unit, exercise=exercise)
        total_questions = total_question_exercises[unit][exercise]

    if guidance_text and is_instruction_page_enabled():
        return render_template(
            "exercise/guidance.html",
            unit=unit,
            exercise=exercise,
            is_isolation_mixed=is_isolation_mixed,
            mixed_title_key=get_mixed_title_key(unit, exercise) if is_isolation_mixed else None,
            level_exercise=level_exercise,
            guidance=guidance_text,
            unit_url_path=UNIT_URL_PATH,
            unit_name=UNIT_NAME[language][unit],
            answered_questions=answered_questions,
            total_questions=total_questions,
        )

    return redirect(url_for("routes.exercise_page", unit=unit, exercise=exercise))


@routes_bp.route("/unit/<unit>/exercise/<int:exercise>")
def exercise_page(unit, exercise):
    """Pick the next question and render the exercise page (consuming any pending `session['feedback']` for inline feedback).

    In mixed pool mode, `exercise` is the URL/entry exercise, `question_exercise` is the sibling exercise owning
    the picked question, and `feedback_exercise` is the sibling exercise from the previously answered question.
    """
    early_response, language, isolation_pool = _guard_exercise_request(unit, exercise)
    if early_response:
        return early_response

    is_isolation_mixed = bool(isolation_pool)

    if is_isolation_mixed:
        picked = pick_pooled_isolation_question(session, unit, isolation_pool)
        if picked is None:
            return render_exercise_completed_template(
                session, unit, exercise, language, isolation_pool=isolation_pool
            )
        question_exercise, question_id = picked
        answered_questions, total_questions = compute_pool_question_counts(session, unit, isolation_pool)
    else:
        question_exercise = exercise
        question_id = pick_a_question(session, unit, exercise)
        answered_questions = compute_answered_questions(session, unit, exercise=exercise)
        total_questions = total_question_exercises[unit][exercise]

    formated_instruction = format_instruction(unit, question_exercise, language)
    formated_question_text = format_question(unit, question_exercise, language, question_id)

    correct_answer = get_correct_answer(unit, question_exercise, question_id, language)

    raw_prev_ex = (session.get("feedback") or {}).get("previous_exercise")
    feedback_exercise = int(raw_prev_ex) if raw_prev_ex is not None else exercise
    result, user_answer, previous_question_id, translation, cefr_level, commentary = read_feedback(session)

    feedback_message = format_feedback(
        unit, feedback_exercise, language, previous_question_id, user_answer, translation, cefr_level, commentary
    )
    previous_question = load_question_text(unit, feedback_exercise, previous_question_id)
    correction = format_correction(
        unit,
        feedback_exercise,
        language,
        result,
        user_answer,
        previous_question,
        question_id=previous_question_id,
    )

    hint = format_hint(unit, question_exercise, language, question_id)
    guidance_popup = format_guidance(unit, question_exercise, language)
    proverb = get_text_proverb(language)
    is_feedback_box = not is_feedback_enabled()

    exercise_is_input = is_exercise_input(unit, question_exercise)
    exercise_is_word_order = is_exercise_word_order(unit, question_exercise)
    exercise_is_writing = is_exercise_writing(unit, question_exercise)

    word_order_words = format_options_word_order(unit, question_exercise, question_id)
    level_exercise = get_level_from_exercise(unit, exercise)

    return render_template(
        "exercise/exercise.html",
        unit=unit,
        exercise=exercise,
        question_exercise=question_exercise,
        feedback_exercise=feedback_exercise,
        is_isolation_mixed=is_isolation_mixed,
        mixed_title_key=get_mixed_title_key(unit, exercise) if is_isolation_mixed else None,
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
        answered_questions=answered_questions,
        total_questions=total_questions,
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
    """Grade a submitted answer (deterministic normalization or LLM prompt for writing exercises), record progress, and redirect.

    Resolves `target_exercise` from form `question_exercise` when inside a mixed pool; writes `session['feedback']`
    and `session['current_exercise']`; silently finalizes a sibling exercise mid-pool as soon as its last question
    is answered correctly. Redirects to `feedback_page` for writing exercises or when feedback pages are enabled.
    """
    language = get_language(request, session)

    if request.method == "GET":
        return redirect(url_for("routes.exercise_page", unit=unit, exercise=exercise))

    isolation_pool = get_active_isolation_pool(unit, exercise)
    target_exercise = exercise
    if isolation_pool:
        raw_q_ex = request.form.get("question_exercise")
        if raw_q_ex is not None and raw_q_ex.isdecimal():
            parsed_q_ex = int(raw_q_ex)
            if parsed_q_ex in isolation_pool:
                target_exercise = parsed_q_ex

    init_session_key(session, unit, target_exercise, "progress")
    init_session_key(session, unit, target_exercise, "falses")

    user_answer = request.form.get("answer", "")
    question_id = request.form.get("nr")

    if question_id is None or not question_id.isdecimal():
        abort(400, description=t("errors.invalid_question_id"))

    if is_exercise_writing(unit, target_exercise):
        prompt = format_prompt(unit, target_exercise, language, question_id, user_answer)
        response = get_response_from_prompt(unit, target_exercise, prompt, on_usage=log_prompt_usage)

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
        is_answer_correct = is_user_answer_correct(unit, target_exercise, question_id, user_answer, language)

    result = "correct" if is_answer_correct else "incorrect"

    if is_answer_correct:
        register_progress(session, unit, target_exercise, question_id)
    elif question_id not in session[unit][str(target_exercise)]["falses"]:
        if is_exercise_writing(unit, target_exercise):
            register_incorrect_answer(
                session,
                unit,
                target_exercise,
                question_id,
                user_answer,
                translation=translation,
                cefr_level=cefr_level,
                commentary=commentary,
            )
        else:
            register_incorrect_answer(session, unit, target_exercise, question_id, user_answer)

    session.modified = True

    update_session_dictionary(session, "feedback", "result", result)
    update_session_dictionary(session, "feedback", "user_answer", user_answer)
    update_session_dictionary(session, "feedback", "previous_question_id", question_id)
    update_session_dictionary(session, "feedback", "previous_exercise", target_exercise)
    update_session_dictionary(session, "current_exercise", "unit", unit)
    update_session_dictionary(session, "current_exercise", "exercise", exercise)
    update_session_dictionary(session, "current_exercise", "question_exercise", target_exercise)
    update_session_dictionary(session, "current_exercise", "question_id", question_id)

    # In mixed isolation mode, silently finalize a sibling exercise in the background
    # as soon as its last question is answered, while other siblings still remain.
    if (
        isolation_pool
        and is_answer_correct
        and is_exercise_finished(session, unit, target_exercise)
        and not is_isolation_pool_finished(session, unit, isolation_pool)
    ):
        finalize_exercise_completion(session, unit, target_exercise, session.get("feedback") or {})

    if is_feedback_enabled() or is_exercise_writing(unit, target_exercise):
        route = "routes.feedback_page"
    else:
        route = "routes.exercise_page"

    return redirect(url_for(route, unit=unit, exercise=exercise))


@routes_bp.route("/feedback/unit/<unit>/exercise/<int:exercise>")
def feedback_page(unit, exercise):
    """Render the dedicated intermediate feedback page for the question just graded in `check_answer`.

    Reads `session['current_exercise']` (redirecting back to `exercise_page` on mismatch) and destructively
    pops `session['feedback']` via `read_feedback`.
    """
    early_response, language, isolation_pool = _guard_exercise_request(unit, exercise)
    if early_response:
        return early_response

    current_exercise = session.get("current_exercise")

    if (
        not current_exercise
        or current_exercise.get("unit") != unit
        or int(current_exercise.get("exercise")) != int(exercise)
    ):
        return redirect(url_for("routes.exercise_page", unit=unit, exercise=exercise))

    is_isolation_mixed = bool(isolation_pool)
    raw_q_ex = current_exercise.get("question_exercise")
    if is_isolation_mixed and raw_q_ex is not None and int(raw_q_ex) in isolation_pool:
        question_exercise = int(raw_q_ex)
    else:
        question_exercise = exercise

    question_id = current_exercise.get("question_id")

    formated_instruction = format_instruction(unit, question_exercise, language)
    formated_question_text = format_question(unit, question_exercise, language, question_id)

    result, user_answer, previous_question_id, translation, cefr_level, commentary = read_feedback(session)

    feedback_message = format_feedback(
        unit, question_exercise, language, question_id, user_answer, translation, cefr_level, commentary
    )
    previous_question = format_question(unit, question_exercise, language, question_id)
    correction = format_correction(
        unit,
        question_exercise,
        language,
        result,
        user_answer,
        previous_question,
        question_id=question_id,
    )

    guidance_popup = format_guidance(unit, question_exercise, language)
    proverb = get_text_proverb(language)
    is_feedback_box = True

    exercise_is_input = is_exercise_input(unit, question_exercise)
    exercise_is_writing = is_exercise_writing(unit, question_exercise)
    level_exercise = get_level_from_exercise(unit, exercise)

    if is_isolation_mixed:
        answered_questions, total_questions = compute_pool_question_counts(session, unit, isolation_pool)
    else:
        answered_questions = compute_answered_questions(session, unit, exercise=exercise)
        total_questions = total_question_exercises[unit][exercise]

    return render_template(
        "exercise/feedback.html",
        unit=unit,
        exercise=exercise,
        feedback_exercise=question_exercise,
        is_isolation_mixed=is_isolation_mixed,
        mixed_title_key=get_mixed_title_key(unit, exercise) if is_isolation_mixed else None,
        level_exercise=level_exercise,
        question_text=formated_question_text,
        instruction_text=formated_instruction,
        nr=question_id,
        previous_question_id=previous_question_id,
        result=result,
        feedback_message=feedback_message,
        user_answer=user_answer,
        unit_url_path=UNIT_URL_PATH,
        unit_name=UNIT_NAME[language][unit],
        answered_questions=answered_questions,
        total_questions=total_questions,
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
