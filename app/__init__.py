from flask import Flask
from dotenv import load_dotenv

from app.config import Config
from app.routes import user_bp


load_dotenv()


def create_app():
    app = Flask(__name__)

    app.config.from_object(Config)

    app.register_blueprint(user_bp)

    return app