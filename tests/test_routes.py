"""
Тесты для маршрутов
"""

import sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from notes_app import db
from notes_app.models import Note


class TestNoteRoutes:
    """Тесты для веб-маршрутов"""

    def test_list_notes_page(self, client):
        """Тест загрузки страницы со списком заметок"""
        response = client.get("/notes/")
        assert response.status_code == 200
        assert b"Notes" in response.data or b"&#1055;&#1086;" in response.data

    def test_create_note_page_get(self, client):
        """Тест загрузки страницы создания заметки"""
        response = client.get("/notes/create")
        assert response.status_code == 200

    def test_create_note_post(self, client, app):
        """Тест создания заметки через форму"""
        response = client.post("/notes/create", data={
            "title": "Test Note",
            "content": "Test Content"
        }, follow_redirects=True)

        assert response.status_code == 200

        with app.app_context():
            note = Note.query.filter_by(title="Test Note").first()
            assert note is not None
            assert note.content == "Test Content"

    def test_create_note_validation(self, client):
        """Тест валидации при создании заметки"""
        response = client.post("/notes/create", data={
            "title": "",
            "content": ""
        })

        assert response.status_code == 200

    def test_edit_note_page(self, client, sample_note):
        """Тест загрузки страницы редактирования"""
        response = client.get(f"/notes/{sample_note}/edit")
        assert response.status_code == 200

    def test_edit_note_post(self, client, app, sample_note):
        """Тест редактирования заметки"""
        response = client.post(f"/notes/{sample_note}/edit", data={
            "title": "Updated Title",
            "content": "Updated Content"
        }, follow_redirects=True)

        assert response.status_code == 200

        with app.app_context():
            note = Note.get_by_id(sample_note)
            assert note.title == "Updated Title"

    def test_delete_note(self, client, app, sample_note):
        """Тест удаления заметки"""
        response = client.post(f"/notes/{sample_note}/delete", follow_redirects=True)

        assert response.status_code == 200

        with app.app_context():
            note = Note.query.get(sample_note)
            assert note is None

    def test_view_note(self, client, sample_note):
        """Тест просмотра заметки"""
        response = client.get(f"/notes/{sample_note}")
        assert response.status_code == 200


class TestNoteAPI:
    """Тесты для REST API"""

    def test_api_get_notes(self, client, sample_note):
        """Тест API получения заметок"""
        response = client.get("/notes/api/notes")
        assert response.status_code == 200
        data = response.get_json()
        assert isinstance(data, list)

    def test_api_create_note(self, client, app):
        """Тест API создания заметки"""
        response = client.post("/notes/api/notes", json={
            "title": "API Note",
            "content": "API Content"
        })

        assert response.status_code == 201
        data = response.get_json()
        assert data["title"] == "API Note"
        assert data["content"] == "API Content"

    def test_api_create_note_validation(self, client):
        """Тест валидации API"""
        response = client.post("/notes/api/notes", json={
            "title": ""
        })

        assert response.status_code == 400

    def test_api_get_note(self, client, sample_note):
        """Тест API получения одной заметки"""
        response = client.get(f"/notes/api/notes/{sample_note}")
        assert response.status_code == 200
        data = response.get_json()
        assert data["title"] == "Test Note"

    def test_api_update_note(self, client, app, sample_note):
        """Тест API обновления заметки"""
        response = client.put(f"/notes/api/notes/{sample_note}", json={
            "title": "Updated",
            "content": "Updated Content"
        })

        assert response.status_code == 200

        with app.app_context():
            note = Note.get_by_id(sample_note)
            assert note.title == "Updated"

    def test_api_delete_note(self, client, app, sample_note):
        """Тест API удаления заметки"""
        response = client.delete(f"/notes/api/notes/{sample_note}")

        assert response.status_code == 204

        with app.app_context():
            note = Note.query.get(sample_note)
            assert note is None







