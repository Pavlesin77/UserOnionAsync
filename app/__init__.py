import os
from flask import Flask
from flask_jwt_extended import JWTManager
from redis import Redis
from rq import Queue
from dotenv import load_dotenv

from app.extensions import db, migrate
from app.presentation.http.resources.user import blp as user_blp
from app.presentation.http.resources.user_inactive import blp as admin_blp
from app.presentation.http.resources.user_queries import blp as queries_blp

jwt = JWTManager()


def create_app():
    load_dotenv(".env")  # učitava varijable iz .env fajla
    app = Flask(__name__)

    # =====================
    # Osnovna konfiguracija
    # =====================
    app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DATABASE_URL")
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["JWT_SECRET_KEY"] = os.getenv("JWT_SECRET_KEY", "dev-secret-key")
    # app.config["JWT_ACCESS_TOKEN_EXPIRES"] = False

    # =====================
    # Flask-Smorest / OpenAPI
    # =====================
    app.config["API_TITLE"] = "Mini Tasker API"
    app.config["API_VERSION"] = "v1"
    app.config["OPENAPI_VERSION"] = "3.0.3"
    app.config["OPENAPI_URL_PREFIX"] = "/"
    app.config["OPENAPI_SWAGGER_UI_PATH"] = "/swagger-ui"
    app.config["OPENAPI_SWAGGER_UI_URL"] = "https://cdn.jsdelivr.net/npm/swagger-ui-dist/"

    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)

    redis_url = os.getenv("REDIS_URL", "redis://localhost:6379/0")
    redis_conn = Redis.from_url(redis_url)
    app.queue = Queue("default", connection=redis_conn)

    app.register_blueprint(user_blp)
    app.register_blueprint(admin_blp)
    app.register_blueprint(queries_blp)

    return app
