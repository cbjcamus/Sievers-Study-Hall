import os

from webapp.app_factory import create_app

app = create_app(
    database_uri="sqlite:///dev.db",
    secret_key="this_is_a_secret_key_for_local_environment",
    with_migrate=True,
)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8080"))  # Default to 8080 if PORT is not set
    app.run(host="0.0.0.0", port=port)
