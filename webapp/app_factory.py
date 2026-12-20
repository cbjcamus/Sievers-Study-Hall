import os
from datetime import timedelta
from pathlib import Path

from flask import Flask, request, session
from sqlalchemy import inspect, text
from werkzeug.middleware.proxy_fix import ProxyFix

from users.users.models import User, db
from webapp.anki import generate_all_anki_decks
from webapp.extensions import login_manager, mail, migrate
from webapp.i18n import LANG_CODES, get_lang_code, t
from webapp.routes import routes_bp

BASE_DIR = Path(__file__).resolve().parent.parent


@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))


def create_app(
    database_uri: str,
    secret_key: str,
    *,
    with_migrate: bool = False,
    generate_anki: bool = True,
    secure_cookies: bool = False,
) -> Flask:
    """Create and configure the Flask application."""
    app = Flask(
        __name__,
        static_url_path="/webapp/static",
        static_folder="webapp/static",
        template_folder="webapp/templates",
        root_path=str(BASE_DIR),
        instance_path=str(BASE_DIR / "instance"),
    )
    app.wsgi_app = ProxyFix(app.wsgi_app, x_proto=1, x_host=1)
    app.secret_key = secret_key

    app.config["SQLALCHEMY_DATABASE_URI"] = database_uri
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    app.config["MAIL_SERVER"] = "smtp.gmail.com"
    app.config["MAIL_PORT"] = 587
    app.config["MAIL_USE_TLS"] = True
    app.config["MAIL_USERNAME"] = os.environ.get("MAIL_USERNAME")
    app.config["MAIL_PASSWORD"] = os.environ.get("MAIL_PASSWORD")

    app.config["SESSION_PERMANENT"] = True
    app.config["PERMANENT_SESSION_LIFETIME"] = timedelta(days=30)
    app.config["SESSION_COOKIE_HTTPONLY"] = True
    app.config["SESSION_COOKIE_SAMESITE"] = "Lax"
    app.config["SESSION_COOKIE_SECURE"] = secure_cookies
    app.config["REMEMBER_COOKIE_HTTPONLY"] = True
    app.config["REMEMBER_COOKIE_SAMESITE"] = "Lax"
    app.config["REMEMBER_COOKIE_SECURE"] = secure_cookies

    mail.init_app(app)
    db.init_app(app)
    if with_migrate:
        migrate.init_app(app, db)
    login_manager.init_app(app)

    app.register_blueprint(routes_bp)
    app.jinja_env.globals["t"] = t
    app.jinja_env.globals["LANG_CODES"] = LANG_CODES
    app.jinja_env.globals["current_lang_code"] = lambda: get_lang_code(request, session)

    with app.app_context():
        db.create_all()
        _ensure_bookmark_question_id_column()

    if generate_anki:
        generate_all_anki_decks(app.instance_path)

    return app


def _ensure_bookmark_question_id_column():
    """Add bookmarks.question_id on existing SQLite DBs created before this column existed."""
    inspector = inspect(db.engine)
    if "bookmarks" not in inspector.get_table_names():
        return
    columns = {col["name"] for col in inspector.get_columns("bookmarks")}
    if "question_id" not in columns:
        db.session.execute(text("ALTER TABLE bookmarks ADD COLUMN question_id INTEGER"))
        db.session.commit()
