from flask import Flask, render_template


def register_routes(app: Flask) -> None:
    @app.route("/")
    def home() -> str:
        return render_template("home.html")

    @app.route("/about")
    def about() -> str:
        return render_template("about.html")
