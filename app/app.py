"""HTTP-приложение для учебного CI-конвейера."""

from flask import Flask, jsonify


def create_app():
    """Создаёт экземпляр приложения."""
    application = Flask(__name__)

    @application.get("/health")
    def health():
        """Возвращает стабильный контракт проверки жизнеспособности."""
        return jsonify(status="ok")

    @application.get("/")
    def index():
        """Возвращает информацию о версии."""
        return jsonify(service="devops-ci-app", version="1.1.0-maslov", status="running")

    return application


app = create_app()
