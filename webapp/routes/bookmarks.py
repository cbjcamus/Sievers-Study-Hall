from typing import cast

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

from . import routes_bp

session = cast(dict, session)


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
    bookmark_id = request.form.get("bookmark_id")

    # Case 1: coming from the bookmarks page -> delete by ID
    if bookmark_id:
        bookmark = Bookmark.query.filter_by(
            id=int(bookmark_id),
            user_id=current_user.id,
        ).first()

        if bookmark:
            db.session.delete(bookmark)
            db.session.commit()

            if request.headers.get("X-Requested-With") == "XMLHttpRequest":
                return jsonify({"bookmarked": False, "deleted": True})

        if request.headers.get("X-Requested-With") == "XMLHttpRequest":
            return jsonify({"bookmarked": False})

        return redirect(request.referrer or url_for("routes.home"))

    # Case 2: coming from an exercise page -> toggle by full payload
    unit = request.form["unit"]
    exercise = int(request.form["exercise"])
    raw_qid = request.form.get("question_id")
    question_id = int(raw_qid) if raw_qid and raw_qid.isdigit() else None
    level = request.form["level"]
    result = request.form["result"]
    user_answer = request.form.get("user_answer") or ""
    feedback_message = request.form["feedback_message"]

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

    if request.headers.get("X-Requested-With") == "XMLHttpRequest":
        return jsonify({"bookmarked": bookmarked})

    next_url = request.form.get("next") or request.referrer or url_for("routes.home")
    return redirect(next_url)
