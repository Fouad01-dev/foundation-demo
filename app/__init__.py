from flask import Flask

from .routes import register_routes


def create_app(testing: bool = False) -> Flask:
    app = Flask(__name__)
    app.config["TESTING"] = testing
    register_routes(app)
    return app
