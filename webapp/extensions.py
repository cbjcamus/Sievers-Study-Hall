from flask_login import LoginManager
from flask_mail import Mail
from flask_migrate import Migrate

mail = Mail()
login_manager = LoginManager()
login_manager.login_view = "routes.signin"
migrate = Migrate()
