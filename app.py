"""Application entry point wiring core, service, and web layers."""

import os
from flask import Flask

from services import StorageService, TeamService
from web import create_blueprint


def create_app(data_dir: str | None = None) -> Flask:
    """Construct the Flask application with separated storage, team, and web layers."""
    base_dir = os.path.dirname(os.path.abspath(__file__))
    resolved_data_dir = data_dir or os.path.join(base_dir, "data")

    flask_app = Flask(
        __name__,
        template_folder=os.path.join(base_dir, "web", "templates"),
        static_folder=os.path.join(base_dir, "web", "static"),
    )

    storage = StorageService(resolved_data_dir)
    team_service = TeamService()
    flask_app.register_blueprint(create_blueprint(storage, team_service))
    return flask_app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
