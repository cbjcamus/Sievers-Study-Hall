import hashlib
import hmac

from flask import (
    current_app,
    flash,
    redirect,
    render_template,
    request,
    session,
    url_for,
)
from flask_login import current_user, login_required, login_user, logout_user
from itsdangerous import BadSignature, SignatureExpired, URLSafeTimedSerializer
from sqlalchemy.exc import SQLAlchemyError

from users.progress.register_update import (
    clean_session_after_signing_up,
    merge_anonymous_progress_in_database,
)
from users.users.models import User, db
from users.users.settings import get_or_create_settings
from webapp.i18n import t
from webapp.logging.email_notifications import send_password_reset_email
from webapp.logging.logging import log_new_signup

from . import routes_bp, safe_redirect_target

RESET_SALT = "password-reset"  # just a constant string


def _make_serializer():
    # uses your Flask SECRET_KEY
    return URLSafeTimedSerializer(current_app.config["SECRET_KEY"])


def _password_fingerprint(user) -> str:
    return hashlib.sha256((user.password_hash or "").encode("utf-8")).hexdigest()[:16]


def generate_reset_token(user):
    """Create a timed reset token embedding a password-hash fingerprint so the link auto-invalidates once the password changes."""
    s = _make_serializer()
    return s.dumps({"uid": user.id, "pw": _password_fingerprint(user)}, salt=RESET_SALT)


def verify_reset_token(token, max_age_seconds=3600):
    """Validate a reset token's signature, expiry, and current password-hash fingerprint; return the `User` or None."""
    s = _make_serializer()
    try:
        data = s.loads(token, salt=RESET_SALT, max_age=max_age_seconds)
    except SignatureExpired:
        return None  # token valid but expired
    except BadSignature:
        return None
    uid = data.get("uid")
    pw_fp = data.get("pw")
    if uid is None or not isinstance(pw_fp, str):
        return None
    user = db.session.get(User, uid)
    if not user or not hmac.compare_digest(pw_fp, _password_fingerprint(user)):
        return None
    return user


# --- Forgot password: request form ---
@routes_bp.route("/forgot-password", methods=["GET", "POST"])
def forgot_password():
    if current_user.is_authenticated:
        return redirect(url_for("routes.settings"))

    if request.method == "POST":
        email = (request.form.get("email") or "").strip().lower()
        user = User.query.filter_by(email=email).first()
        if user:
            token = generate_reset_token(user)
            reset_url = url_for("routes.reset_password", token=token, _external=True, _scheme="https")
            send_password_reset_email(email, reset_url)
            current_app.logger.info(f"[reset-link] {reset_url}")
            flash(t("auth.flash_reset_sent"), "info")
            if current_app.debug:
                flash(t("auth.flash_dev_reset_link", reset_url=reset_url), "info")
        else:
            flash(t("auth.flash_reset_sent"), "info")
        return redirect(url_for("routes.signin"))

    return render_template("authorization/forgot_password.html")


# --- Reset password: uses token ---
@routes_bp.route("/reset-password/<token>", methods=["GET", "POST"])
def reset_password(token):
    if current_user.is_authenticated:
        return redirect(url_for("routes.settings"))

    user = verify_reset_token(token)
    if not user:
        flash(t("auth.flash_reset_invalid"), "error")
        return redirect(url_for("routes.forgot_password"))

    if request.method == "POST":
        pw1 = request.form.get("password") or ""
        pw2 = request.form.get("password2") or ""
        if not pw1 or not pw2:
            flash(t("auth.flash_passwords_required"), "error")
            return redirect(url_for("routes.reset_password", token=token))
        if pw1 != pw2:
            flash(t("auth.flash_passwords_mismatch"), "error")
            return redirect(url_for("routes.reset_password", token=token))
        if len(pw1) < 8:
            flash(t("auth.flash_password_min_length"), "error")
            return redirect(url_for("routes.reset_password", token=token))

        user.set_password(pw1)
        db.session.commit()
        flash(t("auth.flash_password_updated"), "success")
        return redirect(url_for("routes.signin"))

    return render_template("authorization/reset_password.html", token=token)


@routes_bp.route("/signin", methods=["GET", "POST"])
def signin():
    if current_user.is_authenticated:
        return redirect(url_for("routes.settings"))

    if request.method == "POST":
        email = (request.form.get("email") or "").strip().lower()
        password = request.form.get("password") or ""
        remember = bool(request.form.get("remember"))

        user = User.query.filter_by(email=email).first()
        if not user or not user.check_password(password):
            flash(t("auth.flash_invalid_credentials"), "error")
            return redirect(url_for("routes.signin"))

        login_user(user, remember=remember)
        next_url = safe_redirect_target(request.args.get("next"), url_for("routes.home"))

        try:
            get_or_create_settings(current_user.id)
        except SQLAlchemyError:
            current_app.logger.warning("Could not initialize user settings", exc_info=True)

        return redirect(next_url)

    return render_template("authorization/signin.html", homepage=t("common.homepage"))


@routes_bp.route("/signup", methods=["GET", "POST"])
def signup():
    """Register a new user, log them in, migrate any anonymous session progress into the DB, and clear session progress keys."""
    if current_user.is_authenticated:
        return redirect(url_for("routes.settings"))

    if request.method == "POST":
        email = (request.form.get("email") or "").strip().lower()
        pw1 = request.form.get("password") or ""
        pw2 = request.form.get("password2") or ""

        if not email or not pw1 or not pw2:
            flash(t("auth.flash_email_required"), "error")
            return redirect(url_for("routes.signup"))
        if pw1 != pw2:
            flash(t("auth.flash_passwords_mismatch"), "error")
            return redirect(url_for("routes.signup"))
        if User.query.filter_by(email=email).first():
            flash(t("auth.flash_email_registered"), "error")
            return redirect(url_for("routes.signup"))

        user = User(email=email)
        user.set_password(pw1)
        db.session.add(user)
        db.session.commit()

        login_user(user)

        log_new_signup(user)
        merge_anonymous_progress_in_database(session)
        clean_session_after_signing_up(session)

        try:
            get_or_create_settings(current_user.id)
        except SQLAlchemyError:
            current_app.logger.warning("Could not initialize user settings", exc_info=True)

        return redirect(url_for("routes.home"))

    return render_template("authorization/signup.html", homepage=t("common.homepage"))


@routes_bp.route("/signout", methods=["POST"])
@login_required
def signout():
    logout_user()
    flash(t("auth.flash_signed_out"), "info")
    return redirect(url_for("routes.signin"))