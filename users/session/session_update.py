def ensure_session_dictionary(session, dictionary):
    """Initialize session[dictionary] as an empty dict if missing or not a dict."""
    if dictionary not in session or not isinstance(session[dictionary], dict):
        session[dictionary] = {}


def update_session_dictionary(session, dictionary, key, value):
    """Set session[dictionary][key] = value via a dict copy so Flask detects the session mutation."""
    ensure_session_dictionary(session, dictionary)

    data = dict(session[dictionary])
    data[key] = value
    session[dictionary] = data


def read_session_dictionary(session, dictionary, key, default=None):
    """Read session[dictionary].get(key, default). Side effect: initializes session[dictionary] = {} if absent."""
    ensure_session_dictionary(session, dictionary)

    return session[dictionary].get(key, default)


def delete_session_dictionary(session, dictionary, key):
    ensure_session_dictionary(session, dictionary)
    session[dictionary].pop(key, None)


def read_feedback(session):
    """Destructively pop session['feedback'] and return (result, user_answer, previous_question_id, translation, cefr_level, commentary)."""
    ensure_session_dictionary(session, "feedback")

    feedback = session.pop("feedback", None) or {}
    result = feedback.get("result")
    user_answer = feedback.get("user_answer")
    previous_question_id = feedback.get("previous_question_id")
    translation = feedback.get("translation", "")
    cefr_level = feedback.get("cefr_level", "")
    commentary = feedback.get("commentary", "")

    return result, user_answer, previous_question_id, translation, cefr_level, commentary


def add_new_id_in_session(session, dictionary, key, question_id):
    """Append `question_id` to the list at session[dictionary][key] without mutating the existing list in place."""
    ensure_session_dictionary(session, dictionary)

    key_list = read_session_dictionary(session, dictionary, key, default=[])
    key_list = key_list + [question_id]

    update_session_dictionary(session, dictionary, key, key_list)