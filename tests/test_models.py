"""
Тесты для моделей
"""

import sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from notes_app import db
from notes_app.models import Note


def test_note_creation(app):
    """Тест создания заметки"""
    with app.app_context():
        note = Note(title="Test", content="Content")
        db.session.add(note)
        db.session.commit()

        assert note.id is not None
        assert note.title == "Test"
        assert note.content == "Content"


def test_note_to_dict(app, sample_note):
    """Тест конвертирования заметки в словарь"""
    with app.app_context():
        note = Note.get_by_id(sample_note)
        note_dict = note.to_dict()

        assert note_dict["id"] == note.id
        assert note_dict["title"] == "Test Note"
        assert note_dict["content"] == "Test Content"
        assert "created_at" in note_dict
        assert "updated_at" in note_dict


def test_note_get_all(app, sample_note):
    """Тест получения всех заметок"""
    with app.app_context():
        notes = Note.get_all()
        assert len(notes) >= 1
        titles = [n.title for n in notes]
        assert "Test Note" in titles


def test_note_get_by_id(app, sample_note):
    """Тест получения заметки по ID"""
    with app.app_context():
        note = Note.get_by_id(sample_note)
        assert note.id == sample_note
        assert note.title == "Test Note"


def test_note_update(app, sample_note):
    """Тест обновления заметки"""
    with app.app_context():
        note = Note.get_by_id(sample_note)
        note.title = "Updated Title"
        note.content = "Updated Content"
        note.save()

        updated_note = Note.get_by_id(sample_note)
        assert updated_note.title == "Updated Title"
        assert updated_note.content == "Updated Content"


def test_note_delete(app, sample_note):
    """Тест удаления заметки"""
    with app.app_context():
        note = Note.get_by_id(sample_note)
        note.delete()

        with pytest.raises(Exception):
            Note.get_by_id(sample_note)







