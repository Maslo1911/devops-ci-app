"""HTTP-приложение для учебного CI-конвейера."""

from flask import Flask, jsonify


def create_app():
    """Создаёт экземпляр приложения."""
    application = Flask(__name__)

    @application.get("/health")
    def health():
        """Проверяет жизнеспособность процесса."""
        return jsonify(status="unhealthy")

    @application.get("/")
    def index():
        """Возвращает информацию о версии."""
        return jsonify(service="devops-ci-app", version="1.0.0", status="running")

    return application


app = create_app()
