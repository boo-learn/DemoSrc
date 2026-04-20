"""
Notes App - Flask приложение для управления заметками
"""

import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy

# Инициализируем расширения
db = SQLAlchemy()


def create_app(config_name="development"):
    """
    Фабрика для создания Flask приложения

    Args:
        config_name: Название конфигурации (development, testing, production)

    Returns:
        Flask приложение
    """
    app = Flask(__name__, instance_relative_config=True)

    # Загружаем конфигурацию
    from . import config

    if config_name == "development":
        app.config.from_object(config.DevelopmentConfig)
    elif config_name == "testing":
        app.config.from_object(config.TestingConfig)
    else:
        app.config.from_object(config.ProductionConfig)

    # Инициализируем расширения
    db.init_app(app)

    # Создаем папку instance если её нет
    try:
        os.makedirs(app.instance_path, exist_ok=True)
    except OSError:
        pass

    # Импортируем модели ПЕРЕД регистрацией blueprints
    from .models import Note

    # Создаем таблицы БД
    with app.app_context():
        db.create_all()

        # Регистрируем blueprints ПОСЛЕ создания моделей
        from . import routes
        app.register_blueprint(routes.notes_bp)

    @app.route("/")
    def index():
        """Перенаправляем на главную страницу заметок"""
        from flask import redirect
        return redirect("/notes")

    return app



