import os

from webapp.app_factory import create_app

_secret_key = os.environ.get("FLASK_SECRET_KEY")
_secure_cookies = os.environ.get("SESSION_COOKIE_SECURE", "1").lower() not in {"0", "false", "no"}

app = create_app(
    database_uri=os.environ.get("SQLALCHEMY_DATABASE_URI", "sqlite:///prod.db"),
    secret_key=_secret_key or "secret_key_for_development_environment",
    secure_cookies=_secure_cookies,
)

if not _secret_key:
    app.logger.warning(
        "FLASK_SECRET_KEY is not set; using insecure fallback secret key."
    )
