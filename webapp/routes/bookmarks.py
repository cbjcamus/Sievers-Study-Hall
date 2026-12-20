from typing import cast
from urllib.parse import urlparse

from bs4 import BeautifulSoup
from flask import jsonify, redirect, render_template, request, session, url_for
from flask_login import current_user, login_required

from data.content.unit.unit_content_by_language import UNIT_NAME
from users.questions.content_format import format_correction
from users.users.models import Bookmark, db
from users.users.settings import (
    get_filename_empty_bookmark,
    get_filename_flag,
    get_filename_full_bookmark,
)
from webapp.i18n import get_language

from . import routes_bp, safe_redirect_target

session = cast(dict, session)

_ALLOWED_FEEDBACK_TAGS = {"a", "b", "br", "em", "i", "li", "p", "span", "strong", "sub", "sup", "u", "ul"}
_DROP_CONTENT_TAGS = {"script", "style", "iframe", "object", "embed", "form", "input", "button", "svg", "math"}


def sanitize_feedback_html(raw_html: str) -> str:
    """Strip unsafe tags and attributes from stored bookmark feedback HTML."""
    soup = BeautifulSoup(raw_html or "", "html.parser")
    for tag in list(soup.find_all(True)):
        name = (tag.name or "").lower()
        if name in _DROP_CONTENT_TAGS:
            tag.decompose()
            continue
        if name not in _ALLOWED_FEEDBACK_TAGS:
            tag.unwrap()
            continue
        if name == "a":
            href = (tag.get("href") or "").strip()
            parsed = urlparse(href)
            if parsed.scheme in {"http", "https"} and parsed.netloc:
                new_attrs = {"href": href}
                if tag.get("target") == "_blank":
                    new_attrs["target"] = "_blank"
                    new_attrs["rel"] = "noopener noreferrer"
                tag.attrs = new_attrs
            else:
                tag.unwrap()
        else:
            tag.attrs = {}
    return str(soup)


@routes_bp.route("/bookmarks")
@login_required
def bookmarks():
    language = get_language(request, session)

    bookmark = (
        Bookmark.query
        .filter_by(user_id=current_user.id)
        .order_by(Bookmark.created_at.desc())
        .all()
    )

    return render_template(
        "menu/bookmarks.html",
        unit_name=UNIT_NAME[language],
        bookmarks=bookmark,
        is_feedback_box=True,
        force_full_bookmark=True,
        format_correction=format_correction,
        icon_empty=get_filename_empty_bookmark(),
        icon_full=get_filename_full_bookmark(),
        icon_flag=get_filename_flag(),
        language=language,
    )


@routes_bp.route("/bookmark/toggle", methods=["POST"])
def toggle_bookmark():
    """Create or delete a user bookmark; supports both AJAX (`X-Requested-With: XMLHttpRequest` -> JSON) and form redirect responses.

    Two request modes:
    - `bookmark_id` provided (from /bookmarks): deletes that bookmark if owned by `current_user`.
    - Full exercise payload (`unit`, `exercise`, `result`, `feedback_message`, ...): sanitizes HTML and toggles an exact match.
    """
    is_ajax = request.headers.get("X-Requested-With") == "XMLHttpRequest"

    if not current_user.is_authenticated:
        if is_ajax:
            return jsonify({"error": "Authentication required"}), 401
        return redirect(url_for("routes.signin"))

    bookmark_id = request.form.get("bookmark_id")

    # Case 1: coming from the bookmarks page -> delete by ID
    if bookmark_id:
        try:
            bookmark_id_int = int(bookmark_id)
        except ValueError:
            return (jsonify({"error": "Invalid bookmark_id"}), 400) if is_ajax else ("Invalid bookmark_id", 400)

        bookmark = Bookmark.query.filter_by(
            id=bookmark_id_int,
            user_id=current_user.id,
        ).first()

        if bookmark:
            db.session.delete(bookmark)
            db.session.commit()

            if is_ajax:
                return jsonify({"bookmarked": False, "deleted": True})

        if is_ajax:
            return jsonify({"bookmarked": False})

        return redirect(safe_redirect_target(request.referrer, url_for("routes.bookmarks")))

    # Case 2: coming from an exercise page -> toggle by full payload
    unit = (request.form.get("unit") or "").strip()
    raw_exercise = request.form.get("exercise")
    result = (request.form.get("result") or "").strip()
    raw_feedback_message = request.form.get("feedback_message")

    if not unit or not raw_exercise or result not in {"correct", "incorrect"} or raw_feedback_message is None:
        return (jsonify({"error": "Invalid bookmark payload"}), 400) if is_ajax else ("Invalid bookmark payload", 400)

    try:
        exercise = int(raw_exercise)
    except ValueError:
        return (jsonify({"error": "Invalid exercise"}), 400) if is_ajax else ("Invalid exercise", 400)

    raw_qid = request.form.get("question_id")
    question_id = int(raw_qid) if raw_qid and raw_qid.isdigit() else None
    level = (request.form.get("level") or "").strip()[:8]
    user_answer = request.form.get("user_answer") or ""
    feedback_message = sanitize_feedback_html(raw_feedback_message)

    bookmark = Bookmark.query.filter_by(
        user_id=current_user.id,
        unit=unit,
        exercise=exercise,
        question_id=question_id,
        level=level,
        result=result,
        user_answer=user_answer,
        feedback_message=feedback_message,
    ).first()

    bookmarked = False

    if bookmark:
        db.session.delete(bookmark)
    else:
        db.session.add(Bookmark(
            user_id=current_user.id,
            unit=unit,
            exercise=exercise,
            question_id=question_id,
            level=level,
            result=result,
            user_answer=user_answer,
            feedback_message=feedback_message,
        ))
        bookmarked = True

    db.session.commit()

    if is_ajax:
        return jsonify({"bookmarked": bookmarked})

    fallback = url_for("routes.home")
    next_url = safe_redirect_target(
        request.form.get("next") or request.referrer,
        fallback,
    )
    return redirect(next_url)
