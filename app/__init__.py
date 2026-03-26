from flask import Flask

from .database import init_db
from .routes import main_bp


def create_app() -> Flask:
    app = Flask(
        __name__,
        template_folder="../templates",
        static_folder="../static",
    )
    app.config.from_mapping(
        DATABASE="links.db",
    )

    init_db(app)
    app.register_blueprint(main_bp)

    return app
