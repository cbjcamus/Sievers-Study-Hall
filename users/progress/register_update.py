import time
from datetime import datetime, timezone

from flask_login import current_user

from data.data_processing.exercises import does_unit_exercise_exist
from data.data_processing.total_questions import total_question_exercises
from data.data_processing.units import units
from users.progress.exercise_state_cache import invalidate_user_exercise_states_cache
from users.progress.score import compute_score
from users.session.session_init import init_session_key, is_key_in_exercise
from users.users.models import UserExerciseState, db


def _track_unfinished_exercise(session, unit, ex_int):
    """Record (unit, exercise) in FIFO order for anonymous session eviction."""
    unfinished = list(session.get("unfinished_exercise") or [])
    if not any(
        isinstance(item, (list, tuple)) and len(item) == 2 and item[0] == unit and int(item[1]) == ex_int
        for item in unfinished
    ):
        unfinished.append([unit, ex_int])
        session["unfinished_exercise"] = unfinished


def _remove_unfinished_exercise(session, unit, ex_int):
    """Remove all list/tuple occurrences of (unit, exercise) from unfinished_exercise."""
    unfinished = session.get("unfinished_exercise")
    if not unfinished:
        return
    session["unfinished_exercise"] = [
        item
        for item in unfinished
        if not (
            isinstance(item, (list, tuple))
            and len(item) == 2
            and item[0] == unit
            and int(item[1]) == ex_int
        )
    ]


def _get_or_create_exercise_state(user_id, unit, ex_int):
    row = UserExerciseState.query.filter_by(
        user_id=user_id, unit=unit, exercise=ex_int
    ).first()
    if not row:
        row = UserExerciseState(user_id=user_id, unit=unit, exercise=ex_int, state={})
        db.session.add(row)
    return row


def _commit_exercise_state(row, next_state, completed_at=None):
    now = datetime.now(timezone.utc)
    row.state = next_state
    row.updated_at = now
    if completed_at is not None:
        row.completed_at = completed_at
    db.session.commit()
    invalidate_user_exercise_states_cache()


def register_progress(session, unit, exercise, nr):
    """
    Registers progress for a specific question number in a given unit and exercise.

    Args:
        session (dict): The session dictionary tracking user progress.
        unit (str): The unit identifier.
        exercise (str or int): The exercise identifier.
        nr (int or str): The question number to register as answered.
    """
    ex_int = int(exercise) if not isinstance(exercise, int) else exercise
    nr_int = int(nr) if not isinstance(nr, int) else nr

    if current_user.is_authenticated:
        row = _get_or_create_exercise_state(current_user.id, unit, ex_int)
        s = row.state or {}
        correct_nrs = {int(n) for n in s.get("correct_nrs", [])}
        incorrect = {int(k): v for k, v in (s.get("incorrect") or {}).items()}

        correct_nrs.add(nr_int)

        next_state = {
            "correct_nrs": sorted(correct_nrs),
            "incorrect": {str(k): v for k, v in incorrect.items()},
        }
        if "score" in s:
            next_state["score"] = s["score"]
        if "total_questions" in s:
            next_state["total_questions"] = s["total_questions"]

        _commit_exercise_state(row, next_state)
        return

    init_session_key(session, unit, exercise, "progress")
    session[unit][str(exercise)]["progress"].append(nr)
    _track_unfinished_exercise(session, unit, ex_int)
    session["last_unfinished"] = {"unit": unit, "exercise": ex_int, "ts": int(time.time())}
    session.modified = True


def register_incorrect_answer(
    session,
    unit,
    exercise,
    nr,
    incorrect_answer,
    translation=None,
    cefr_level=None,
    commentary=None,
):
    """
    Stores the user's incorrect answer for a given unit and exercise.
    """
    ex_int = int(exercise) if not isinstance(exercise, int) else exercise
    nr_int = int(nr) if not isinstance(nr, int) else nr

    if current_user.is_authenticated:
        row = _get_or_create_exercise_state(current_user.id, unit, ex_int)
        s = row.state or {}
        correct_nrs = {int(n) for n in s.get("correct_nrs", [])}
        incorrect = {
            int(k): v
            if isinstance(v, dict)
            else {
                "answer": v,
                "translation": "",
                "cefr_level": "",
                "commentary": "",
            }
            for k, v in (s.get("incorrect") or {}).items()
        }

        if nr_int not in correct_nrs and nr_int not in incorrect:
            incorrect[nr_int] = {
                "answer": incorrect_answer or "",
                "translation": translation or "",
                "cefr_level": cefr_level or "",
                "commentary": commentary or "",
            }

        next_state = {
            "correct_nrs": sorted(correct_nrs),
            "incorrect": {str(k): v for k, v in incorrect.items()},
        }
        if "score" in s:
            next_state["score"] = s["score"]
        if "total_questions" in s:
            next_state["total_questions"] = s["total_questions"]

        _commit_exercise_state(row, next_state)
        return

    init_session_key(session, unit, exercise, "falses")
    session[unit][str(exercise)]["falses"].append(nr)
    _track_unfinished_exercise(session, unit, ex_int)
    session["last_unfinished"] = {"unit": unit, "exercise": ex_int, "ts": int(time.time())}
    session.modified = True


def register_result(session, unit, exercise, feedback):
    """
    Finalizes and records the result of a completed exercise and returns its score.
    """
    ex_int = int(exercise) if not isinstance(exercise, int) else exercise
    ex_str = str(ex_int)

    if current_user.is_authenticated:
        total_q = int(total_question_exercises[unit][ex_int] or 0)
        score_val = compute_score(session, unit, ex_int)
        try:
            score_final = float(score_val) if score_val is not None else 0.0
        except (TypeError, ValueError):
            score_final = 0.0

        row = _get_or_create_exercise_state(current_user.id, unit, ex_int)
        old_state = row.state or {}
        next_state = {
            **old_state,
            "score": score_final,
            "total_questions": total_q,
        }
        _commit_exercise_state(
            row,
            next_state,
            completed_at=datetime.now(timezone.utc),
        )

        if unit in session and ex_str in session[unit]:
            for key in ("progress", "falses", "incorrect_answer", "result"):
                session[unit][ex_str].pop(key, None)
        _remove_unfinished_exercise(session, unit, ex_int)
        session.modified = True
        return score_final

    init_session_key(session, unit, exercise, "progress")
    init_session_key(session, unit, exercise, "falses")

    score_exercise = compute_score(session, unit, exercise)
    session[unit][str(exercise)]["result"] = score_exercise

    for key in ("progress", "falses", "incorrect_answer"):
        if is_key_in_exercise(session, unit, exercise, key):
            del session[unit][str(exercise)][key]

    _remove_unfinished_exercise(session, unit, ex_int)

    last_unfinished = session.get("last_unfinished")
    if (
        isinstance(last_unfinished, dict)
        and last_unfinished.get("unit") == unit
        and last_unfinished.get("exercise") == ex_int
    ):
        session.pop("last_unfinished", None)

    session.modified = True
    return score_exercise


def merge_anonymous_progress_in_database(session):
    """Merge any anonymous session exercise progress into the authenticated user's DB rows."""
    if not current_user.is_authenticated:
        return

    for unit in units:
        unit_data = session.get(unit)
        if not isinstance(unit_data, dict):
            continue

        for exercise_str, ex_data in list(unit_data.items()):
            if not isinstance(ex_data, dict):
                continue
            try:
                ex = int(exercise_str)
            except (TypeError, ValueError):
                continue

            if not does_unit_exercise_exist(unit, ex):
                continue

            progress_nrs = [int(n) for n in (ex_data.get("progress") or []) if str(n).isdigit()]
            falses_nrs = [int(n) for n in (ex_data.get("falses") or []) if str(n).isdigit()]
            wrong_texts = list(ex_data.get("incorrect_answer", [])) or []

            has_detail = bool(progress_nrs or falses_nrs)
            has_summary = "result" in ex_data
            if not has_detail and not has_summary:
                continue

            row = _get_or_create_exercise_state(current_user.id, unit, ex)

            if has_summary:
                score = float(ex_data["result"])
                total_questions = total_question_exercises[unit][ex]
                next_state = {"score": score, "total_questions": int(total_questions)}
            else:
                correct = sorted(set(progress_nrs) - set(falses_nrs))
                inc_map = {}
                for i, nr in enumerate(falses_nrs):
                    if nr in correct or nr in inc_map:
                        continue
                    inc_map[nr] = wrong_texts[i] if i < len(wrong_texts) else ""

                s_old = row.state or {}
                old_correct = {int(n) for n in s_old.get("correct_nrs", [])}
                old_incorrect = {int(k): v for k, v in (s_old.get("incorrect") or {}).items()}
                for n in correct:
                    old_incorrect.pop(n, None)
                next_state = {
                    "correct_nrs": sorted(old_correct | set(correct)),
                    "incorrect": {str(k): v for k, v in {**old_incorrect, **inc_map}.items()},
                }

            _commit_exercise_state(row, next_state)
            for key in ("progress", "falses", "incorrect_answer"):
                ex_data.pop(key, None)


def clean_session_after_signing_up(session):
    """Remove anonymous unit/unfinished progress keys from the Flask session."""
    for unit in units:
        session.pop(unit, None)

    session.pop("unfinished_exercise", None)
    session.pop("last_unfinished", None)
