import re
import time
from typing import cast

from flask import (
    abort,
    current_app,
    flash,
    redirect,
    render_template,
    request,
    send_from_directory,
    session,
    url_for,
)
from flask_login import current_user

from data.content.application.icons import STAR_GOLD
from data.content.unit.stars import STARS
from data.content.unit.unit_content_by_language import (
    HOME_DESCRIPTION,
    INTRODUCTION,
    META_DESCRIPTION,
    UNIT_NAME,
)
from data.content.unit.unit_url_path import UNIT_URL_PATH
from data.data_processing.exercises import (
    get_exercises_by_unit_and_level,
    get_level_from_exercise,
    is_exercise_writing,
    levels,
)
from data.data_processing.separations import separations
from data.data_processing.total_questions import (
    highest_exercise_per_unit,
    total_question_exercises,
)
from data.data_processing.units import real_units, units
from users.progress.progress import (
    compute_answered_questions,
    get_all_progress_home_page,
    get_fraction_exercises_finished_by_level,
    get_last_unfinished_exercise,
    get_random_unit_and_lowest_unfinished_exercise,
    get_unfinished_exercises,
    is_exercise_started,
    update_progress_in_home_page,
)
from users.progress.score import get_lowest_scored_exercises, write_score
from users.questions.content_format import format_description
from webapp.anki import (
    ANKI_LEVELS,
    generate_all_anki_decks,
    get_anki_deck_path,
    get_anki_decks_summary,
)
from webapp.i18n import LANG_CODES, get_lang_code, get_language, t
from webapp.logging.email_notifications import send_contact_email

from . import routes_bp

session = cast(dict, session)

CONTACT_EMAIL_MAX_LENGTH = 254
CONTACT_MESSAGE_MAX_LENGTH = 3000
CONTACT_RATE_LIMIT_WINDOW_SECONDS = 600
CONTACT_RATE_LIMIT_MAX_SUBMISSIONS = 3
CONTACT_EMAIL_RE = re.compile(r"^[^@\s\r\n]+@[^@\s\r\n]+\.[^@\s\r\n]+$")

_contact_submissions_by_ip: dict[str, list[float]] = {}


def _get_contact_client_ip() -> str:
    forwarded_for = request.headers.get("X-Forwarded-For") or request.remote_addr or "unknown"
    return forwarded_for.split(",")[0].strip()


def _prune_contact_submissions(now: float) -> None:
    cutoff = now - CONTACT_RATE_LIMIT_WINDOW_SECONDS
    stale_ips = []
    for ip, timestamps in _contact_submissions_by_ip.items():
        recent = [ts for ts in timestamps if ts > cutoff]
        if recent:
            _contact_submissions_by_ip[ip] = recent
        else:
            stale_ips.append(ip)
    for ip in stale_ips:
        _contact_submissions_by_ip.pop(ip, None)


def _is_contact_rate_limited(client_ip: str) -> bool:
    now = time.monotonic()
    cutoff = now - CONTACT_RATE_LIMIT_WINDOW_SECONDS
    recent = [ts for ts in _contact_submissions_by_ip.get(client_ip, []) if ts > cutoff]
    if recent:
        _contact_submissions_by_ip[client_ip] = recent
    else:
        _contact_submissions_by_ip.pop(client_ip, None)
    return len(recent) >= CONTACT_RATE_LIMIT_MAX_SUBMISSIONS


def _record_contact_submission(client_ip: str) -> None:
    now = time.monotonic()
    if len(_contact_submissions_by_ip) > 1000:
        _prune_contact_submissions(now)
    _contact_submissions_by_ip.setdefault(client_ip, []).append(now)


def _render_static_menu_page(slug: str, **context):
    """Render a localized static menu template (about, privacy, legal)."""
    language = get_language(request, session)
    page = {
        "english": f"menu/{slug}_en.html",
        "french": f"menu/{slug}_fr.html",
    }
    return render_template(
        page.get(language, f"menu/{slug}_en.html"),
        homepage=t("common.homepage"),
        **context,
    )


@routes_bp.route("/", endpoint="home")
def home():
    language = get_language(request, session)

    home_description = HOME_DESCRIPTION[language]
    completed_exercises = get_all_progress_home_page(session, units)
    last_unfinished = get_last_unfinished_exercise(session)

    return render_template(
        "home.html",
        unit_name=UNIT_NAME[language],
        title_button=UNIT_NAME[language],
        unit_url_path=UNIT_URL_PATH,
        unit_stars=STARS,
        STAR_GOLD=STAR_GOLD,
        home_description=home_description,
        completed_exercises=completed_exercises,
        highest_exercise=highest_exercise_per_unit,
        user_is_connected=current_user.is_authenticated,
        last_unfinished=last_unfinished,
    )


for unit in units:
    route_path = UNIT_URL_PATH[unit]
    template = "unit.html"

    def make_route(unit=unit, route_path=route_path, template=template):
        """Factory binding `unit` by default arg to register endpoint `routes.dynamic_route_<unit>`."""
        endpoint_name = f"dynamic_route_{unit}"

        @routes_bp.route(route_path, endpoint=endpoint_name)
        def dynamic_route():
            """Render a unit overview page. Side effect: refreshes persisted home-page progress via `update_progress_in_home_page`."""
            language = get_language(request, session)
            introduction = INTRODUCTION[language].get(unit, {})

            exercises_by_level = {
                level: get_exercises_by_unit_and_level(unit, level)
                for level in levels
            }

            update_progress_in_home_page(session, unit)

            return render_template(
                template,
                unit_name=UNIT_NAME[language][unit],
                meta_description=META_DESCRIPTION[language].get(unit) or t("meta.home_description"),
                noindex=unit not in real_units,
                answered_questions=compute_answered_questions,
                total_questions=total_question_exercises,
                score=write_score,
                introduction=introduction,
                format_description=format_description,
                is_exercise_started=is_exercise_started,
                exercises_by_level=exercises_by_level,
                levels=levels,
                separations=separations,
                is_exercise_writing=is_exercise_writing,
            )

        return dynamic_route

    make_route()


@routes_bp.route("/settings", endpoint="settings")
def settings():
    email = current_user.email if current_user.is_authenticated else None

    return render_template(
        "menu/settings.html",
        email=email,
        homepage=t("common.homepage"),
        is_authenticated=current_user.is_authenticated,
    )


@routes_bp.route("/about", methods=["GET", "POST"], endpoint="about")
def about():
    """Render the localized About page and handle contact-form submissions with a hidden `website` honeypot and in-memory per-IP rate limiting."""
    if request.method == "POST":
        lang_arg = request.args.get("lang") if request.args.get("lang") in LANG_CODES else None

        # Silently accept honeypot submissions so automated bots are not tipped off.
        if (request.form.get("website") or "").strip():
            flash(t("contact.success"), "contact_success")
            return redirect(url_for("routes.about", lang=lang_arg, _anchor="contact"))

        email = (request.form.get("email") or "").strip()
        message = (request.form.get("message") or "").strip()

        error = None
        status_code = 400
        client_ip = _get_contact_client_ip()

        if not email:
            error = t("contact.error_email_required")
        elif len(email) > CONTACT_EMAIL_MAX_LENGTH or not CONTACT_EMAIL_RE.match(email):
            error = t("contact.error_email_invalid")
        elif not message:
            error = t("contact.error_message_required")
        elif len(message) > CONTACT_MESSAGE_MAX_LENGTH:
            error = t("contact.error_message_too_long", max_length=CONTACT_MESSAGE_MAX_LENGTH)
        elif _is_contact_rate_limited(client_ip):
            error = t("contact.error_rate_limit")
            status_code = 429

        if error:
            return (
                _render_static_menu_page(
                    "about",
                    contact_email=email,
                    contact_message=message,
                    contact_error=error,
                    contact_max_length=CONTACT_MESSAGE_MAX_LENGTH,
                ),
                status_code,
            )

        try:
            send_contact_email(
                sender_email=email,
                message=message,
                language=get_language(request, session),
                account_email=current_user.email if current_user.is_authenticated else None,
            )
        except Exception:
            current_app.logger.exception("Failed to send contact form email")
            return (
                _render_static_menu_page(
                    "about",
                    contact_email=email,
                    contact_message=message,
                    contact_error=t("contact.error_send_failed"),
                    contact_max_length=CONTACT_MESSAGE_MAX_LENGTH,
                ),
                500,
            )

        _record_contact_submission(client_ip)
        flash(t("contact.success"), "contact_success")
        return redirect(url_for("routes.about", lang=lang_arg, _anchor="contact"))

    default_email = current_user.email if current_user.is_authenticated else ""
    return _render_static_menu_page(
        "about",
        contact_email=default_email,
        contact_message="",
        contact_error=None,
        contact_max_length=CONTACT_MESSAGE_MAX_LENGTH,
    )


@routes_bp.route("/privacy", endpoint="privacy")
def privacy():
    return _render_static_menu_page("privacy")


@routes_bp.route("/legal", endpoint="legal")
def legal():
    return _render_static_menu_page("legal")


@routes_bp.route("/resources", endpoint="resources")
def resources():
    lang_code = get_lang_code(request, session)
    decks = get_anki_decks_summary(current_app.instance_path, lang_code)

    return render_template(
        "menu/resources.html",
        decks=decks,
        lang_code=lang_code,
        homepage=t("common.homepage"),
    )


@routes_bp.route("/resources/anki/<lang_code>/<level>", endpoint="download_anki_deck")
def download_anki_deck(lang_code, level):
    if lang_code not in LANG_CODES or level not in ANKI_LEVELS:
        abort(404)

    deck_path = get_anki_deck_path(current_app.instance_path, lang_code, level)
    if not deck_path.exists():
        generate_all_anki_decks(current_app.instance_path)

    return send_from_directory(
        deck_path.parent,
        deck_path.name,
        as_attachment=True,
        download_name=deck_path.name,
        mimetype="application/octet-stream",
    )


@routes_bp.route("/progress")
def progress():
    language = get_language(request, session)

    fraction_level_finished = {level: get_fraction_exercises_finished_by_level(session, level) for level in levels}
    random_unit_exercise = {level: get_random_unit_and_lowest_unfinished_exercise(session, level) for level in levels}
    unfinished_exercises = get_unfinished_exercises(session)
    lowest_score_exercises = get_lowest_scored_exercises()

    return render_template(
        "menu/progress.html",
        unit_name=UNIT_NAME[language],
        levels=levels,
        fractions=fraction_level_finished,
        random_unit_exercise=random_unit_exercise,
        unfinished_exercises=unfinished_exercises,
        answered_questions=compute_answered_questions,
        total_questions=total_question_exercises,
        score=write_score,
        is_exercise_started=is_exercise_started,
        lowest_score_exercises=lowest_score_exercises,
        get_level_from_exercise=get_level_from_exercise,
        homepage=t("common.homepage"),
    )
