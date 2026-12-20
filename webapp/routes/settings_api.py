from flask import jsonify, request, session
from flask_login import current_user

from users.users.models import UserSettings, db
from users.users.settings import (
    DEFAULT_SETTINGS,
    are_special_characters_enabled,
    get_theme,
    invalidate_user_settings_cache,
)

from . import routes_bp


@routes_bp.route('/api/settings', methods=['GET', 'POST'])
def api_settings():
    """Read or partially update user settings (UserSettings DB row when authenticated, else `session['settings']`).

    POST silently ignores unknown keys or invalid value types, invalidates the per-request settings cache
    for authenticated users, and returns the full merged settings dict with `success: True`.
    """
    if request.method == 'GET':
        if current_user.is_authenticated:
            row = db.session.get(UserSettings, current_user.id)
            settings = row.settings if row and row.settings else {}
        else:
            settings = session.get("settings", {})

        return jsonify({
            key: settings.get(key, default_value)
            for key, default_value in DEFAULT_SETTINGS.items()
        })

    data = request.get_json(silent=True) or {}
    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON payload"}), 400

    row = None
    if current_user.is_authenticated:
        row = db.session.get(UserSettings, current_user.id)
        if not row:
            row = UserSettings(user_id=current_user.id, settings={})
            db.session.add(row)

        settings = dict(row.settings or {})
    else:
        settings = dict(session.get("settings") or {})

    for key, value in data.items():
        if key not in DEFAULT_SETTINGS:
            continue

        if key == "theme":
            if value in {"day", "night"}:
                settings[key] = value
        elif isinstance(DEFAULT_SETTINGS[key], bool) and isinstance(value, bool):
            settings[key] = value

    if current_user.is_authenticated:
        row.settings = settings
        db.session.commit()
        invalidate_user_settings_cache()
    else:
        session["settings"] = settings
        session.modified = True

    return jsonify({
        "success": True,
        **{
            key: settings.get(key, default_value)
            for key, default_value in DEFAULT_SETTINGS.items()
        }
    })


@routes_bp.app_context_processor
def inject_settings_flags():
    """Expose `is_day_mode` and `special_characters_enabled` globally to all Jinja templates."""
    return {
        "is_day_mode": get_theme() == "day",
        "special_characters_enabled": are_special_characters_enabled(),
    }