import os

from webapp.app_factory import create_app

app = create_app(
    database_uri=os.environ.get("SQLALCHEMY_DATABASE_URI", "sqlite:///prod.db"),
    secret_key=os.environ.get("FLASK_SECRET_KEY", "secret_key_for_development_environment"),
)
