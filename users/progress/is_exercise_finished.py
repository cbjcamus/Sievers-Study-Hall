from flask_login import current_user

from data.data_processing.data_loading import load_data_exercise
from users.progress.exercise_state_cache import get_user_exercise_states
from users.questions.pick_a_question import pick_a_question
from users.session.session_init import is_key_in_exercise


def is_exercise_finished(session, unit, exercise):
    """
    Determines whether a given exercise has been completed by the user.

    The exercise is considered finished if:
    - All question IDs in the data match those stored in session['progress'].
    - OR no more questions are available to pick.
    - OR a 'result' key exists in the session for that unit and exercise.

    Args:
        session (dict): The session dictionary tracking user progress.
        unit (str): The unit identifier.
        exercise (str or int): The exercise identifier (converted to string for lookup).

    Returns:
        bool: True if the exercise is complete, False otherwise.
    """
    ex_int = int(exercise) if not isinstance(exercise, int) else exercise

    if current_user.is_authenticated:
        row = get_user_exercise_states(current_user.id).get((unit, ex_int))
        if row and row.completed_at:
            return True

    if is_key_in_exercise(session, unit, exercise, 'progress'):
        data = load_data_exercise(unit, exercise)

        answered_nrs = set(session[unit][str(exercise)]['progress'])

        if set(data["Nr"].astype(str)) == answered_nrs:
            return True

    if is_key_in_exercise(session, unit, exercise, 'result'):
        return True

    return pick_a_question(session, unit, exercise) is None
