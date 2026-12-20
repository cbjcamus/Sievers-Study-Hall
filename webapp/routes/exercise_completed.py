from flask import render_template
from flask_login import current_user

from data.content.unit.unit_content_by_language import UNIT_NAME
from data.content.unit.unit_url_path import UNIT_URL_PATH
from data.data_processing.exercises import get_level_from_exercise
from data.data_processing.total_questions import highest_exercise_per_unit
from users.progress.feedback_exercise_completed import (
    filter_existing_incorrect,
    get_feedback_exercise,
    get_incorrect_answers,
)
from users.progress.progress import (
    get_next_exercise,
    is_exercise_completed,
    update_progress_in_home_page,
)
from users.progress.register_update import register_result
from users.progress.score import write_score, write_score_exercises
from users.questions.content_format import (
    format_correction,
    format_feedback,
    format_question,
)
from users.questions.isolation_pool import get_mixed_title_key
from users.users.settings import (
    get_filename_empty_bookmark,
    get_filename_flag,
    get_filename_full_bookmark,
)
from webapp.logging.logging import log_exercise_completed


def finalize_exercise_completion(session, unit, exercise, feedback=None):
    """Record final score, completion timestamp, logs, and home progress if not already completed."""
    if is_exercise_completed(unit, exercise, session):
        return None

    score_recorded = register_result(session, unit, exercise, feedback or {})
    log_exercise_completed(
        unit,
        int(exercise) if current_user.is_authenticated else exercise,
        score_recorded,
        email=current_user.email if current_user.is_authenticated else None,
    )
    update_progress_in_home_page(session, unit)
    return score_recorded


def render_exercise_completed_template(session, unit, exercise, language, isolation_pool=None):
    """Finalize completion and render the exercise-completed summary page (single exercise or mixed pool).

    Side effects: destructively pops `session['feedback']` and calls `finalize_exercise_completion` (DB commit,
    CSV logging, home-progress update) for each exercise in `isolation_pool` or `[exercise]`.
    Incorrect-answer review details are only populated for authenticated users.
    """
    is_isolation_mixed = bool(isolation_pool)
    feedback = session.pop("feedback", None) or {}
    result = feedback.get("result")
    user_answer = feedback.get("user_answer")
    previous_question_id = feedback.get("previous_question_id")
    raw_prev_ex = feedback.get("previous_exercise")
    feedback_exercise = int(raw_prev_ex) if raw_prev_ex is not None else exercise
    translation = feedback.get("translation")
    cefr_level = feedback.get("cefr_level")
    commentary = feedback.get("commentary")

    previous_question = format_question(unit, feedback_exercise, language, previous_question_id)
    feedback_message = format_feedback(unit, feedback_exercise, language, previous_question_id,
                                       user_answer, translation, cefr_level, commentary)
    last_question_correction = format_correction(
        unit,
        feedback_exercise,
        language,
        result,
        user_answer,
        previous_question,
        question_id=previous_question_id,
    )

    exercises_to_summarize = isolation_pool if is_isolation_mixed else [exercise]

    if current_user.is_authenticated:
        incorrect_exercises = []
        incorrect_question_ids = []
        incorrect_answers = []
        feedbacks = []
        corrections = []

        for ex in exercises_to_summarize:
            incorrect = filter_existing_incorrect(
                unit, ex, get_incorrect_answers(session, unit, ex)
            )
            if not incorrect:
                continue
            ex_qids = [int(k) for k in incorrect]
            ex_answers = [x["answer"] for x in incorrect.values()]
            ex_feedbacks = get_feedback_exercise(session, unit, ex, language, incorrect)
            ex_corrections = [
                format_correction(
                    unit, ex, language, 'incorrect', incorrect_answer, "", question_id=qid
                )
                for qid, incorrect_answer in zip(ex_qids, ex_answers)
            ]
            incorrect_exercises.extend([ex] * len(ex_qids))
            incorrect_question_ids.extend(ex_qids)
            incorrect_answers.extend(ex_answers)
            feedbacks.extend(ex_feedbacks)
            corrections.extend(ex_corrections)

        number_of_incorrect_answers = len(incorrect_question_ids)
    else:
        number_of_incorrect_answers = 0
        incorrect_exercises = []
        incorrect_question_ids = []
        incorrect_answers = []
        feedbacks = []
        corrections = []

    for ex in exercises_to_summarize:
        finalize_exercise_completion(session, unit, ex, feedback)

    next_exercise = get_next_exercise(unit, exercise, highest_exercise_per_unit)

    current_user_not_authenticated = not current_user.is_authenticated

    level_exercise = get_level_from_exercise(unit, exercise)
    pool_score = write_score_exercises(session, unit, isolation_pool) if is_isolation_mixed else None

    return render_template("exercise/exercise_completed.html",
                           unit=unit,
                           exercise=exercise,
                           feedback_exercise=feedback_exercise,
                           is_isolation_mixed=is_isolation_mixed,
                           mixed_title_key=get_mixed_title_key(unit, exercise) if is_isolation_mixed else None,
                           pool_score=pool_score,
                           score=write_score,
                           unit_url_path=UNIT_URL_PATH,
                           unit_name=UNIT_NAME[language][unit],
                           is_feedback_box=True,
                           result=result,
                           feedback_message=feedback_message,
                           user_answer=user_answer,
                           previous_question_id=previous_question_id,
                           previous_question=previous_question,
                           last_question_correction=last_question_correction,
                           number_of_incorrect_answers=number_of_incorrect_answers,
                           incorrect_exercises=incorrect_exercises,
                           incorrect_question_ids=incorrect_question_ids,
                           incorrect_answers=incorrect_answers,
                           feedbacks=feedbacks,
                           format_correction=format_correction,
                           corrections=corrections,
                           level_exercise=level_exercise,
                           icon_full=get_filename_full_bookmark(),
                           icon_empty=get_filename_empty_bookmark(),
                           icon_flag=get_filename_flag(),
                           next_exercise=next_exercise,
                           current_user_not_authenticated=current_user_not_authenticated,
                           )
