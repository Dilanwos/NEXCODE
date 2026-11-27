from pathlib import Path

from flask import Flask, jsonify, render_template
from config import Config


def create_app():
    project_root = Path(__file__).resolve().parent.parent
    app = Flask(
        __name__,
        template_folder=str(project_root / "templates"),
        static_folder=str(project_root / "static"),
    )
    app.config.from_object(Config)

    from app.routes.analyzer import analyzer_bp
    app.register_blueprint(analyzer_bp)

    @app.get("/")
    def index():
        return render_template("index.html")

    @app.errorhandler(413)
    def too_large(_error):
        return jsonify({"error": "El contenido supera el límite permitido de 2 MB."}), 413

    return app
