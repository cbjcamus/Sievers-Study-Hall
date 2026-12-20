from urllib.parse import parse_qsl, urlencode, urlparse, urlunparse

from flask import Blueprint, redirect, request, session, url_for

from webapp.i18n import LANG_CODES, dict_key_for, get_lang_code

routes_bp = Blueprint("routes", __name__)


def safe_redirect_target(target: str | None, fallback: str) -> str:
    """Return target only if it is a safe relative or same-host HTTP(S) URL."""
    if not target or not isinstance(target, str):
        return fallback
    cleaned = target.strip()
    if not cleaned or "\\" in cleaned or any(ord(ch) < 32 for ch in cleaned):
        return fallback
    parsed = urlparse(cleaned)
    if parsed.scheme and parsed.scheme not in {"http", "https"}:
        return fallback
    if parsed.netloc and parsed.netloc != request.host:
        return fallback
    if not parsed.scheme and not parsed.netloc and not cleaned.startswith("/"):
        return fallback
    return cleaned


@routes_bp.app_context_processor
def inject_language():
    code = get_lang_code(request, session)
    return {
        "lang_code": code,
        "language": dict_key_for(code),
    }


@routes_bp.route("/lang/<code>")
def set_lang(code):
    if code not in LANG_CODES:
        return redirect(url_for("routes.home"))

    # Keep the user's language preference in the session
    session["lang"] = code

    # Return to the page the user came from (same-host only)
    fallback = url_for("routes.home")
    target = safe_redirect_target(request.referrer, fallback)

    # Add/replace ?lang=xx while preserving other query parameters
    parsed = urlparse(target)
    query = dict(parse_qsl(parsed.query))
    query["lang"] = code

    target = urlunparse(parsed._replace(query=urlencode(query)))

    return redirect(target)


# Import submodules so their route decorators run
from . import (  # noqa: F401
    authorization,
    background,
    bookmarks,
    exercise_actions,
    exercises,
    menu,
    seo,
    settings_api,
)

__all__ = ["routes_bp"]