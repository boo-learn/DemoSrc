"""
Конфигурация приложения
"""

import os
from pathlib import Path


class Config:
    """Базовая конфигурация"""
    
    # Flask
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key-change-in-production")
    
    # SQLAlchemy
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_RECORD_QUERIES = True
    
    # Приложение
    APP_NAME = "Notes App"
    APP_VERSION = "0.1.0"
    
    # Пагинация
    ITEMS_PER_PAGE = 10


class DevelopmentConfig(Config):
    """Конфигурация для разработки"""
    
    DEBUG = True
    TESTING = False
    
    # SQLAlchemy
    basedir = Path(__file__).parent.parent.parent
    SQLALCHEMY_DATABASE_URI = f"sqlite:///{basedir}/instance/notes.db"
    
    # Логирование
    LOG_LEVEL = "DEBUG"


class TestingConfig(Config):
    """Конфигурация для тестирования"""
    
    DEBUG = True
    TESTING = True
    
    # SQLAlchemy - используем in-memory БД
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"
    
    # Логирование
    LOG_LEVEL = "DEBUG"


class ProductionConfig(Config):
    """Конфигурация для production"""
    
    DEBUG = False
    TESTING = False
    
    # SQLAlchemy
    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL",
        "sqlite:///notes.db"
    )
    
    # Логирование
    LOG_LEVEL = "INFO"

