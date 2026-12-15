from flask import session
from flask_login import current_user

from users.users.models import UserSettings, db

DEFAULT_SETTINGS = {
    "feedback_enabled": True,
    "theme": "night",
    "special_characters_enabled": True,
    "instruction_page_enabled": True,
    "hide_options_word_order": False,
}

_THEMED_ICONS = {
    "empty_bookmark": ("icons/bookmark/empty_day.png", "icons/bookmark/empty.png"),
    "full_bookmark": ("icons/bookmark/full_day.png", "icons/bookmark/full.png"),
    "flag": ("icons/flag/flag_black.png", "icons/flag/flag_white.png"),
}


def _get_setting(key: str):
    default = DEFAULT_SETTINGS[key]
    if current_user.is_authenticated:
        row = UserSettings.query.get(current_user.id)
        if row and row.settings:
            return row.settings.get(key, default)
        return default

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


def get_filename_empty_bookmark():
    return _get_themed_icon("empty_bookmark")


def get_filename_full_bookmark():
    return _get_themed_icon("full_bookmark")


def get_filename_flag():
    return _get_themed_icon("flag")


def get_or_create_settings(user_id):
    """Fetch a user's settings row, creating or backfilling defaults if needed."""
    row = UserSettings.query.get(user_id)
    if not row:
        row = UserSettings(user_id=user_id, settings=dict(DEFAULT_SETTINGS))
        db.session.add(row)
        db.session.commit()
    else:
        changed = False
        for k, v in DEFAULT_SETTINGS.items():
            if k not in row.settings:
                row.settings[k] = v
                changed = True
        if changed:
            db.session.commit()
    return row
