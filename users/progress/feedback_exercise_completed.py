from flask_login import current_user

from data.data_processing.data_loading import load_data_exercise
from data.data_processing.exercises import is_exercise_writing
from users.progress.exercise_state_cache import get_user_exercise_states
from users.questions.content_format import format_feedback


def get_incorrect_answers(session, unit, exercise):
    """
    Retrieve the incorrect-answer map for a specific unit and exercise.

    Always returns a dict (empty if no incorrect answers or state row exist).
    """
    ex_int = int(exercise) if not isinstance(exercise, int) else exercise

    if current_user.is_authenticated:
        row = get_user_exercise_states(current_user.id).get((unit, ex_int))

        if row and row.state:
            incorrect = row.state.get("incorrect") or {}
            return {
                k: v if isinstance(v, dict) else {
                    "answer": v,
                    "translation": "",
                    "cefr_level": "",
                    "commentary": "",
                }
                for k, v in incorrect.items()
            }
        return {}

    exercise_state = session.get(unit, {}).get(str(exercise), {})
    ids = exercise_state.get("falses", [])
    answers = exercise_state.get("incorrect_answer", [])

    return {
        int(question_id): answer
        for question_id, answer in zip(ids, answers)
    }


def filter_existing_incorrect(unit, exercise, incorrect):
    """Return only incorrect-answer entries whose question Nr still exists in the CSV."""
    if not incorrect:
        return {}

    data = load_data_exercise(unit, exercise)
    if data.empty or "Nr" not in data.columns:
        return {}

    valid_nrs = set(data["Nr"].astype(int))
    filtered = {}
    for key, value in incorrect.items():
        try:
            nr_int = int(key)
        except (TypeError, ValueError):
            continue
        if nr_int in valid_nrs:
            filtered[str(nr_int)] = value
    return filtered


def get_feedback_exercise(session, unit, exercise, language, incorrect):
    """
    Generate detailed feedback messages for all valid incorrect answers in an exercise,
    preserving their recorded order without pandas Categorical/copy pitfalls.
    """
    if not incorrect:
        return []

    is_writing = is_exercise_writing(unit, exercise)
    feedbacks = []
    for key, entry in incorrect.items():
        try:
            question_id = int(key)
        except (TypeError, ValueError):
            continue

        if isinstance(entry, dict):
            user_answer = entry.get("answer")
            translation = entry.get("translation", "") if is_writing else None
            cefr_level = entry.get("cefr_level", "") if is_writing else None
            commentary = entry.get("commentary", "") if is_writing else None
        else:
            user_answer = entry
            translation = None
            cefr_level = None
            commentary = None

        formatted = format_feedback(
            unit,
            exercise,
            language,
            question_id,
            user_answer=user_answer,
            translation=translation,
            cefr_level=cefr_level,
            commentary=commentary,
        )
        if formatted is not None:
            feedbacks.append(formatted)

    return feedbacks
