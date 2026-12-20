import random

from flask_login import current_user
from sqlalchemy.dialects.sqlite import insert

from data.data_processing.exercises import (
    df_exercises,
    does_unit_exercise_exist,
    get_exercises_by_level,
    get_level_from_exercise,
)
from data.data_processing.total_questions import (
    highest_exercise_per_unit,
    total_question_exercises,
)
from users.progress.exercise_state_cache import get_user_exercise_states
from users.progress.is_exercise_finished import is_exercise_finished
from users.session.session_init import is_key_in_exercise
from users.users.models import UserExerciseState, UserUnitHomeProgress, db


def compute_completed_exercises(session, unit, highest_exercise):
    highest_exercise_unit = highest_exercise[unit]

    finished_exercises = 0
    for exercise in range(1, highest_exercise_unit + 1):
        if is_exercise_finished(session, unit, exercise):
            finished_exercises = finished_exercises + 1

    return finished_exercises


def get_next_exercise(unit, current_exercise, highest_exercise):
    highest_exercise_unit = highest_exercise[unit]

    if current_exercise == highest_exercise_unit:
        return None

    else:
        return current_exercise + 1


def update_progress_in_home_page(session, unit):
    """Persist completed exercise count for a unit (upserts UserUnitHomeProgress when authenticated, else session['progress']).

    Side effect: for authenticated users, pops session[unit] and session['progress'][unit] to keep cookie size small.
    """
    completed_exercises = compute_completed_exercises(session, unit, highest_exercise_per_unit)

    if current_user.is_authenticated:

        if unit in session:
            session.pop(unit, None)
            session.modified = True

        '''
        row = UserUnitHomeProgress.query.filter_by(
            user_id=current_user.id,
            unit=unit
        ).first()

        if row is None:
            row = UserUnitHomeProgress(
                user_id=current_user.id,
                unit=unit,
                completed_exercises=completed_exercises,
            )
            db.session.add(row)
        else:
            row.completed_exercises = completed_exercises

        db.session.commit()
        '''

        stmt = insert(UserUnitHomeProgress).values(
            user_id=current_user.id,
            unit=unit,
            completed_exercises=completed_exercises
        )

        stmt = stmt.on_conflict_do_update(
            index_elements=["user_id", "unit"],
            set_={"completed_exercises": stmt.excluded.completed_exercises}
        )

        db.session.execute(stmt)
        db.session.commit()

        if "progress" in session:
            session["progress"].pop(unit, None)

            if not session["progress"]:
                session.pop("progress", None)

            session.modified = True

        return

    progress = session.setdefault("progress", {})
    progress[unit] = completed_exercises
    session.modified = True


def get_progress_home_page(session, unit):
    """Return completed exercise count for a unit: int if tracked, '–' (str) for logged-in users with no record, or 0 for anonymous users."""
    if current_user.is_authenticated:
        row = UserUnitHomeProgress.query.filter_by(
            user_id=current_user.id,
            unit=unit
        ).first()

        if row is not None:
            return row.completed_exercises

        elif "progress" in session and unit in session["progress"]:
            return session["progress"][unit]

        return "–"

    else:
        if "progress" in session and unit in session["progress"]:
            return session["progress"][unit]

        else:
            return 0


def get_all_progress_home_page(session, unit_list):
    """Fetch home-page completed exercise counts for all units in a single DB query."""
    session_progress = session.get("progress") or {}

    if current_user.is_authenticated:
        rows = UserUnitHomeProgress.query.filter_by(user_id=current_user.id).all()
        db_progress = {row.unit: row.completed_exercises for row in rows}
        result = {}
        for unit in unit_list:
            if unit in db_progress:
                result[unit] = db_progress[unit]
            elif unit in session_progress:
                result[unit] = session_progress[unit]
            else:
                result[unit] = "–"
        return result

    return {unit: session_progress.get(unit, 0) for unit in unit_list}


def compute_answered_questions(session, unit, exercise=None):
    """
    Computes the number of answered questions for a given unit or a specific exercise.

    If an exercise is provided, delegates to compute_answered_questions_exercise().
    If not, delegates to compute_answered_questions_unit() to count all answered questions across the unit.
    Returns 0 by default if neither condition is met (defensive fallback).

    Args:
        session (dict): The session dictionary tracking user progress.
        unit (str): The unit identifier.
        exercise (str or None): Optional exercise identifier.

    Returns:
        int: The number of answered questions.
    """
    if exercise is not None:
        return compute_answered_questions_exercise(session, unit, exercise)

    elif exercise is None:
        return compute_answered_questions_unit(session, unit)

    else:
        return 0


def compute_answered_questions_unit(session, unit):
    """
    Computes the total number of answered questions across all exercises within a unit.

    Iterates through all exercises from 1 up to the highest exercise number (inclusive),
    and sums the number of answered questions for each using compute_answered_questions_exercise().

    Args:
        session (dict): The session dictionary tracking user progress.
        unit (str): The unit identifier.

    Returns:
        int: The total number of answered questions in the unit.
    """
    answered_questions = 0
    for exercise in range(1, highest_exercise_per_unit[unit] + 1):
        answered_questions_exercise = compute_answered_questions_exercise(session, unit, exercise)
        answered_questions = answered_questions + answered_questions_exercise
    return int(answered_questions)


def compute_answered_questions_exercise(session, unit, exercise):
    """Return the number of answered questions for a single exercise (or total questions if completed).

    For authenticated users, reads from the request-cached UserExerciseState row (checking
    'score'/'result'/completed_at for completion, else counting 'correct_nrs', legacy 'correct_ids',
    or 'answered.correct'). For anonymous users, reads session[unit][str(exercise)]['result'|'progress'].
    """

    ex_int = int(exercise) if not isinstance(exercise, int) else exercise

    # DB-first path for authenticated users
    if current_user.is_authenticated:
        row = get_user_exercise_states(current_user.id).get((unit, ex_int))
        if not row or not row.state:
            return 0

        s = row.state or {}
        finished = ("score" in s) or ("result" in s) or (row.completed_at is not None)

        if finished:
            total = total_question_exercises[unit][ex_int]
            return int(total or 0)

        # Not finished → number of correct so far
        if "correct_nrs" in s:
            return len(s["correct_nrs"])
        elif "correct_ids" in s:
            return len(s["correct_ids"])
        elif "answered" in s:
            return int((s["answered"] or {}).get("correct", 0))
        return 0

    if is_key_in_exercise(session, unit, exercise, 'result'):
        # return compute_total_questions(unit, exercise=exercise)
        return total_question_exercises[unit][ex_int]

    elif is_key_in_exercise(session, unit, exercise, 'progress'):
        return len(session[unit][str(exercise)]['progress'])

    else:
        return 0


def is_exercise_started(session, unit, exercise):
    """Return True if the user has any recorded progress, incorrect answers, or completion for (unit, exercise)."""
    ex_int = int(exercise)
    ex_str = str(ex_int)

    if current_user.is_authenticated:
        row = get_user_exercise_states(current_user.id).get((unit, ex_int))

        if not row:
            return False

        state = row.state or {}
        return bool(
            state.get("correct_nrs")
            or state.get("incorrect")
            or row.completed_at is not None
        )

    state = session.get(unit, {}).get(ex_str, {})
    return bool(
        state.get("progress")
        or state.get("falses")
        or state.get("incorrect_answer")
        or "result" in state
        or "score" in state
    )


def is_exercise_completed_db(user_id, unit, exercise):
    row = get_user_exercise_states(user_id).get((unit, exercise))

    if not row or not row.state:
        return False

    return "score" in row.state


def is_exercise_completed_session(session, unit, exercise):
    unit_data = session.get(unit, {})
    exercise_data = unit_data.get(str(exercise), {})

    return exercise_data.get("result") is not None


def is_exercise_completed(unit, exercise, session):
    """Return True if (unit, exercise) is completed (DB 'score' when authenticated, else session 'result').

    Note: parameter order is (unit, exercise, session), unlike is_exercise_completed_session(session, unit, exercise).
    """
    if current_user.is_authenticated:
        return is_exercise_completed_db(current_user.id, unit, exercise)
    return is_exercise_completed_session(session, unit, exercise)


def get_fraction_exercises_finished_by_level(session, level):
    """Return the rounded completion percentage (int 0–100, not a 0–1 fraction) for a CEFR level, or 0.0 if empty."""
    df_level = get_exercises_by_level(level)

    if df_level.empty:
        return 0.0

    total = len(df_level)
    done = 0

    for _, row in df_level.iterrows():
        unit = row["unit"]
        exercise = row["exercise"]

        if is_exercise_completed(unit, exercise, session):
            done += 1

    fraction = done / total

    return round(fraction * 100)


def get_random_unit_and_lowest_unfinished_exercise(session, level):
    """Pick a random unit with unfinished exercises at `level` and return (unit, min_unfinished_exercise), or (None, None)."""
    df_level = get_exercises_by_level(level)

    if df_level.empty:
        return None, None

    unfinished_rows = []

    for _, row in df_level.iterrows():
        unit = row["unit"]
        exercise = row["exercise"]

        if not is_exercise_completed(unit, exercise, session):
            unfinished_rows.append((unit, exercise))

    if not unfinished_rows:
        return None, None

    unfinished_units = list({unit for unit, _ in unfinished_rows})
    chosen_unit = random.choice(unfinished_units)

    unfinished_exercises_in_unit = [
        exercise
        for unit, exercise in unfinished_rows
        if unit == chosen_unit
    ]

    chosen_exercise = min(unfinished_exercises_in_unit)

    return chosen_unit, chosen_exercise


def get_unfinished_exercises(session, df=df_exercises):
    """Return up to 10 (unit, exercise) pairs that have been started but not completed, in `df` row order."""

    if df.empty:
        return []

    unfinished = []

    for _, row in df.iterrows():
        unit = row["unit"]
        exercise = row["exercise"]

        if not is_exercise_completed(unit, exercise, session) and is_exercise_started(session, unit, exercise):
            unfinished.append((unit, exercise))

            if len(unfinished) >= 10:
                break

    return unfinished


def _build_unfinished_summary(
    session,
    unit: str,
    exercise: int,
    token_suffix,
    *,
    answered: int | None = None,
) -> dict | None:
    """Build the resume-banner dict {unit, exercise, answered, total, level, token}, or None if invalid/already complete."""
    if not does_unit_exercise_exist(unit, exercise):
        return None
    total = int(total_question_exercises.get(unit, {}).get(exercise, 0) or 0)
    if total <= 0:
        return None
    if answered is None:
        answered = compute_answered_questions_exercise(session, unit, exercise)
    if answered >= total:
        return None
    return {
        "unit": unit,
        "exercise": exercise,
        "answered": answered,
        "total": total,
        "level": get_level_from_exercise(unit, exercise),
        "token": f"{unit}:{exercise}:{token_suffix}",
    }


def get_last_unfinished_exercise(session) -> dict | None:
    """Return metadata for the most recently updated unfinished exercise, or None."""
    if current_user.is_authenticated:
        rows = (
            UserExerciseState.query.filter_by(user_id=current_user.id, completed_at=None)
            .order_by(UserExerciseState.updated_at.desc())
            .all()
        )
        for row in rows:
            state = row.state or {}
            if "score" in state or "result" in state:
                continue
            if not (state.get("correct_nrs") or state.get("incorrect")):
                continue
            if "correct_nrs" in state:
                answered = len(state["correct_nrs"])
            elif "correct_ids" in state:
                answered = len(state["correct_ids"])
            else:
                answered = 0
            ts = int(row.updated_at.timestamp()) if row.updated_at else 0
            summary = _build_unfinished_summary(
                session,
                row.unit,
                int(row.exercise),
                ts,
                answered=answered,
            )
            if summary is not None:
                return summary
        return None

    last = session.get("last_unfinished")
    if isinstance(last, dict):
        unit = last.get("unit")
        try:
            exercise = int(last.get("exercise"))
        except (TypeError, ValueError):
            exercise = None

        if (
            unit
            and exercise is not None
            and does_unit_exercise_exist(unit, exercise)
            and is_exercise_started(session, unit, exercise)
            and not is_exercise_completed_session(session, unit, exercise)
        ):
            summary = _build_unfinished_summary(session, unit, exercise, last.get("ts", 0))
            if summary is not None:
                return summary

    # Fallback for anonymous sessions created before `last_unfinished` tracking existed.
    unfinished = get_unfinished_exercises(session)
    for unit, exercise in unfinished:
        answered = compute_answered_questions_exercise(session, unit, exercise)
        summary = _build_unfinished_summary(session, unit, int(exercise), answered)
        if summary is not None:
            return summary

    return None
