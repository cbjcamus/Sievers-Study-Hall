from flask import g, has_app_context, session
from flask_login import current_user

from users.users.models import UserSettings, db

DEFAULT_SETTINGS = {
    "feedback_enabled": True,
    "theme": "night",
    "special_characters_enabled": True,
    "instruction_page_enabled": True,
    "hide_options_word_order": False,
    "mix_isolation_exercises": False,
    "mix_short_writing_exercises": False,
}

_THEMED_ICONS = {
    "empty_bookmark": ("icons/bookmark/empty_day.png", "icons/bookmark/empty.png"),
    "full_bookmark": ("icons/bookmark/full_day.png", "icons/bookmark/full.png"),
    "flag": ("icons/flag/flag_black.png", "icons/flag/flag_white.png"),
}


def _get_cached_user_settings(user_id: int) -> dict:
    """Return a user's settings dict, cached on flask.g for the current request."""
    if has_app_context():
        cache = getattr(g, "_user_settings_cache", None)
        if cache is not None and cache.get("user_id") == user_id:
            return cache["settings"]

    row = db.session.get(UserSettings, user_id)
    settings_dict = dict(row.settings) if row and row.settings else {}

    if has_app_context():
        g._user_settings_cache = {"user_id": user_id, "settings": settings_dict}

    return settings_dict


def invalidate_user_settings_cache():
    """Clear the per-request user settings cache after a DB write."""
    if has_app_context() and hasattr(g, "_user_settings_cache"):
        delattr(g, "_user_settings_cache")


def _get_setting(key: str):
    default = DEFAULT_SETTINGS[key]
    if current_user.is_authenticated:
        return _get_cached_user_settings(current_user.id).get(key, default)

    return session.get("settings", {}).get(key, default)


def _get_themed_icon(name: str) -> str:
    day_icon, night_icon = _THEMED_ICONS[name]
    return day_icon if get_theme() == "day" else night_icon


def is_feedback_enabled():
    return _get_setting("feedback_enabled")


def get_theme():
    return _get_setting("theme")


def are_special_characters_enabled():
    return _get_setting("special_characters_enabled")


def is_instruction_page_enabled():
    return _get_setting("instruction_page_enabled")


def are_options_in_word_order_exercises_hidden():
    return _get_setting("hide_options_word_order")


def is_mix_isolation_exercises_enabled():
    return _get_setting("mix_isolation_exercises")


def is_mix_short_writing_exercises_enabled():
    return _get_setting("mix_short_writing_exercises")


def get_filename_empty_bookmark():
    return _get_themed_icon("empty_bookmark")


def get_filename_full_bookmark():
    return _get_themed_icon("full_bookmark")


def get_filename_flag():
    return _get_themed_icon("flag")


def get_or_create_settings(user_id):
    """Fetch a user's settings row, creating or backfilling defaults if needed."""
    row = db.session.get(UserSettings, user_id)
    if not row:
        row = UserSettings(user_id=user_id, settings=dict(DEFAULT_SETTINGS))
        db.session.add(row)
        db.session.commit()
        invalidate_user_settings_cache()
    else:
        changed = False
        for k, v in DEFAULT_SETTINGS.items():
            if k not in row.settings:
                row.settings[k] = v
                changed = True
        if changed:
            db.session.commit()
            invalidate_user_settings_cache()
    return row
