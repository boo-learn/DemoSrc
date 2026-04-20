"""
Конфигурация для pytest
"""

import sys
from pathlib import Path
import pytest

# Добавляем src папку в путь
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from notes_app import create_app, db
from notes_app.models import Note


@pytest.fixture
def app():
    """Создать приложение для тестирования"""
    app = create_app("testing")

    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()


@pytest.fixture
def client(app):
    """Создать тестового клиента"""
    return app.test_client()


@pytest.fixture
def runner(app):
    """Создать CLI runner"""
    return app.test_cli_runner()


@pytest.fixture
def sample_note(app):
    """Создать пример заметки и вернуть ID"""
    with app.app_context():
        note = Note(
            title="Test Note",
            content="Test Content"
        )
        db.session.add(note)
        db.session.commit()
        note_id = note.id
        return note_id




