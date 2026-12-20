from flask_login import current_user

from data.data_processing.total_questions import (
    highest_exercise_per_unit,
    total_question_exercises,
)
from users.progress.exercise_state_cache import get_user_exercise_states
from users.session.session_init import init_session_key, is_key_in_exercise


def update_score_in_session(session, unit):
    score = session.setdefault('score', {})

    score[unit] = compute_score_unit(session, unit)

    session.modified = True


def write_score(session, unit, exercise=None):
    """
    Computes and returns the score as a percentage string for a given unit or exercise.

    Delegates the score calculation to compute_score(). If no score is available (None),
    returns an empty string. Otherwise, formats the score as a whole-number percentage string.

    Args:
        session (dict): The session dictionary tracking user performance.
        unit (str): The unit identifier.
        exercise (str or None): Optional exercise identifier. If None, computes the total unit score.

    Returns:
        str: The score as a percentage string (e.g., "85%"), or an empty string if no score is available.
    """
    score = compute_score(session, unit, exercise=exercise)

    if score is None:
        return ""

    else:
        return f'{int(100 * score)}%'


def write_score_exercises(session, unit, exercises):
    """Format the aggregated score across a list of exercises as a percentage string."""
    score = compute_score_exercises(session, unit, exercises)
    if score is None:
        return ""
    return f'{int(100 * score)}%'


def compute_score_exercises(session, unit, exercises):
    """Compute the combined score across a specific list of exercises within a unit."""
    trues_total = 0
    falses_total = 0
    for exercise in exercises:
        trues_ex, falses_ex = compute_trues_and_falses(session, unit, exercise)
        trues_total += trues_ex
        falses_total += falses_ex
    return compute_ratio_correct_answers(trues_total, falses_total)


def compute_score(session, unit, exercise=None):
    """
    Computes the score for a specific exercise or for the entire unit.

    If an exercise is specified, delegates to compute_score_exercise().
    If no exercise is given, computes the overall score across all exercises in the unit
    using compute_score_unit(). Returns None if neither condition is met (defensive fallback).

    Args:
        session (dict): The session dictionary tracking user results.
        unit (str): The unit identifier.
        exercise (str or None): Optional exercise identifier.

    Returns:
        float or None: The score as a float between 0 and 1, or None if no data is available.
    """
    if exercise is not None:
        return compute_score_exercise(session, unit, exercise)

    elif exercise is None:
        return compute_score_unit(session, unit)

    else:
        return None


def compute_score_unit(session, unit):
    """Aggregate trues/falses across all exercises in `unit` and return the ratio (float 0–1) or None."""
    trues_unit = 0
    falses_unit = 0
    for exercise in range(1, highest_exercise_per_unit[unit] + 1):
        trues_exercise, falses_exercise = compute_trues_and_falses(session, unit, exercise)
        trues_unit = trues_unit + trues_exercise
        falses_unit = falses_unit + falses_exercise
    return compute_ratio_correct_answers(trues_unit, falses_unit)


def compute_score_exercise(session, unit, exercise):
    """Return the exercise score as a float in [0, 1], or None if no attempts exist.

    Authenticated users read from the request-cached UserExerciseState row (preferring stored 'score'/'result'
    when finished, else recomputing from trues/falses). Anonymous users read session[unit][str(exercise)]['result'|'progress'].
    """
    ex_int = int(exercise) if not isinstance(exercise, int) else exercise

    if current_user.is_authenticated:
        row = get_user_exercise_states(current_user.id).get((unit, ex_int))
        if not row or not (row.state or {}):
            return None

        s = row.state or {}
        finished = ("score" in s) or ("result" in s) or (row.completed_at is not None)

        # If finished and score is stored, return it directly.
        if finished and ("score" in s or "result" in s):
            try:
                return float(s.get("score", s.get("result")))
            except (TypeError, ValueError):
                # fall through to recompute from counts
                pass

        # Otherwise compute from trues/falses (mirrors anonymous logic)
        trues, falses = compute_trues_and_falses(session, unit, ex_int)
        denominator = trues + falses
        if denominator <= 0:
            # If finished but no stored score and counts are empty, try total-based fallback.
            if finished:
                total = s.get("total_questions")
                if total is None:
                    # total = compute_total_questions(unit, ex_int)
                    total = total_question_exercises[unit][ex_int]
                total = int(total or 0)
                if total > 0:
                    # With no counts we can't infer split → return None rather than 0.
                    return None
            return None
        return compute_ratio_correct_answers(trues, falses)

    else:
        if is_key_in_exercise(session, unit, exercise, 'result'):
            return session[unit][str(exercise)]['result']

        elif is_key_in_exercise(session, unit, exercise, 'progress'):
            trues, falses = compute_trues_and_falses(session, unit, exercise)
            return compute_ratio_correct_answers(trues, falses)
        else:
            return None


def compute_ratio_correct_answers(trues, falses):
    """
    Computes the fraction of correct answers over the total number of answers.

    If both trues and falses are zero, returns None to indicate that no score can be computed.

    Args:
        trues (int): Number of correct answers.
        falses (int): Number of incorrect answers.

    Returns:
        float or None: The score as a float between 0 and 1, or None if no answers were given.
    """
    if trues + falses == 0:
        return None
    else:
        return round(trues / (trues + falses), 2)


def compute_trues_and_falses(session, unit, exercise):
    """Return (trues, falses) for an exercise from DB (authenticated) or session (anonymous).

    When completed, derives counts proportionally from the stored score * total_questions; otherwise counts
    unique correct-without-mistake vs incorrect question IDs.
    Side effect: for anonymous users with 'progress' set, ensures session[unit][str(exercise)]['falses'] exists.
    """

    ex_int = int(exercise) if not isinstance(exercise, int) else exercise

    if current_user.is_authenticated:
        row = get_user_exercise_states(current_user.id).get((unit, ex_int))
        if not row or not row.state:
            return 0, 0

        state = row.state or {}
        total = state.get("total_questions")
        if total is None:
            total = total_question_exercises[unit][ex_int]
        total = int(total or 0)

        # Finished path: DB has score/result or completed_at set
        if "score" in state or "result" in state or row.completed_at:
            try:
                score = float(state.get("score", state.get("result", 0.0)) or 0.0)
            except (TypeError, ValueError):
                score = 0.0
            trues = round(score * total)
            falses = max(total - trues, 0)
            return trues, falses

        # Unfinished path: use sets of Nrs like session logic
        correct_nrs = {int(n) for n in (state.get("correct_nrs") or state.get("correct_ids") or [])}
        incorrect_nrs = {int(k) for k in (state.get("incorrect") or {})}
        trues = len(correct_nrs - incorrect_nrs)
        falses = len(incorrect_nrs)
        return trues, falses

    else:
        if is_key_in_exercise(session, unit, exercise, 'result'):
            result_exercise = session[unit][str(exercise)]['result']
            # trues = result_exercise * compute_total_questions(unit, exercise=exercise)
            trues = result_exercise * total_question_exercises[unit][ex_int]
            # falses = (1 - result_exercise) * compute_total_questions(unit, exercise=exercise)
            falses = (1 - result_exercise) * total_question_exercises[unit][ex_int]

        elif is_key_in_exercise(session, unit, exercise, 'progress'):
            init_session_key(session, unit, exercise, 'falses')
            trues = len( set(session[unit][str(exercise)]['progress']) - set(session[unit][str(exercise)]['falses']) )
            falses = len(session[unit][str(exercise)]['falses'])

        else:
            trues = 0
            falses = 0
        return trues, falses


def get_lowest_scored_exercises(limit=10):
    """Return up to `limit` completed (unit, exercise, score) tuples sorted by lowest score (empty for anonymous users)."""
    if not current_user.is_authenticated:
        return []

    rows = get_user_exercise_states(current_user.id).values()

    scored = [
        (row.unit, row.exercise, (row.state or {}).get("score"))
        for row in rows
        if (row.state or {}).get("score") is not None
    ]

    scored.sort(key=lambda x: x[2])

    return scored[:limit]