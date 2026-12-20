from typing import cast

from flask import session
from flask_login import current_user

from data.data_processing.units import units
from users.session.session_init import is_key_in_exercise, is_key_in_session
from webapp.logging.logging import log_progress_deleted_from_session
from webapp.logging.print_session import session_size

from . import routes_bp

session = cast(dict, session)


@routes_bp.before_request
def ensure_session_keys_exist_and_make_session_permanent():
    """Mark every session permanent and ensure the FIFO `unfinished_exercise` eviction queue exists."""
    session.permanent = True

    if 'unfinished_exercise' not in session:
        session['unfinished_exercise'] = []

    # print_complete_session(session)
    # print_session_size(session)
    # print_user_info_from_db()
    # session.clear()


@routes_bp.before_request
def clear_progress_for_unconnected_users():
    """Drop cached home-page `progress` summary for anonymous users once cookie size exceeds 3000 bytes (4 KB browser cap)."""
    if (
        not current_user.is_authenticated
        and session_size(session) > 3000
        and is_key_in_session(session, "progress")
    ):
        session.pop("progress")


@routes_bp.before_request
def delete_old_unfinished_exercise():
    """Shrink oversized sessions (>3500 bytes) by evicting the oldest unfinished exercise, or wiping non-auth keys if the queue is empty.

    Important: when `unfinished_exercise` is empty, only {'_user_id', '_fresh', '_id', 'csrf_token'} survive; add any new
    must-keep session keys to `keys_to_keep`.
    """
    if session_size(session) > 3500:
        if not session['unfinished_exercise']:
            keys_to_keep = {"_user_id", "_fresh", "_id", "csrf_token"}
            for key in list(session.keys()):
                if key not in keys_to_keep:
                    session.pop(key, None)
            # session.clear()
        else:
            unfinished = list(session["unfinished_exercise"])
            unit, exercise = unfinished.pop(0)
            session["unfinished_exercise"] = unfinished

            if unit in session and str(exercise) in session[unit]:
                log_progress_deleted_from_session(unit, exercise)
                del session[unit][str(exercise)]

            last_unfinished = session.get("last_unfinished")
            if (
                isinstance(last_unfinished, dict)
                and last_unfinished.get("unit") == unit
                and last_unfinished.get("exercise") == int(exercise)
            ):
                session.pop("last_unfinished", None)

            session.modified = True


@routes_bp.after_request
def clear_empty_unit_dictionary(response):
    """Prune empty unfinished exercise entries (`progress == []` and no `result`) from session when cookie size exceeds 3000 bytes."""
    if session_size(session) > 3000:
        for unit in units:
            for exercise in range(100):
                if (
                    is_key_in_exercise(session, unit, exercise, "progress")
                    and len(session[unit][str(exercise)]["progress"]) == 0
                    and is_key_in_exercise(session, unit, exercise, "result") is False
                ):
                    unit_dict = session.get(unit, {})
                    unit_dict.pop(str(exercise), None)
                    session[unit] = unit_dict
    return response