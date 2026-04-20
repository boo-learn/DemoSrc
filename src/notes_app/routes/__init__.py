"""
Маршруты приложения
"""

from flask import Blueprint, render_template, request, redirect, url_for, jsonify
from ..models import Note

# Создаем blueprint
notes_bp = Blueprint(
    "notes",
    __name__,
    url_prefix="/notes",
    template_folder="../templates",
    static_folder="../static"
)


# Web маршруты

@notes_bp.route("/", methods=["GET"])
def list_notes():
    """Страница со списком всех заметок"""
    notes = Note.get_all()
    return render_template("index.html", notes=notes)


@notes_bp.route("/create", methods=["GET", "POST"])
def create_note():
    """Создание новой заметки"""
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        content = request.form.get("content", "").strip()

        if not title or not content:
            return render_template(
                "edit.html",
                error="Заголовок и содержание не могут быть пустыми"
            )

        note = Note(title=title, content=content)
        note.save()
        return redirect(url_for("notes.list_notes"))

    return render_template("edit.html")


@notes_bp.route("/<int:note_id>/edit", methods=["GET", "POST"])
def edit_note(note_id):
    """Редактирование заметки"""
    note = Note.get_by_id(note_id)

    if request.method == "POST":
        title = request.form.get("title", "").strip()
        content = request.form.get("content", "").strip()

        if not title or not content:
            return render_template(
                "edit.html",
                note=note,
                error="Заголовок и содержание не могут быть пустыми"
            )

        note.title = title
        note.content = content
        note.save()
        return redirect(url_for("notes.list_notes"))

    return render_template("edit.html", note=note)


@notes_bp.route("/<int:note_id>/delete", methods=["POST"])
def delete_note(note_id):
    """Удаление заметки"""
    note = Note.get_by_id(note_id)
    note.delete()
    return redirect(url_for("notes.list_notes"))


@notes_bp.route("/<int:note_id>", methods=["GET"])
def view_note(note_id):
    """Просмотр одной заметки"""
    note = Note.get_by_id(note_id)
    return render_template("view.html", note=note)


# API маршруты

@notes_bp.route("/api/notes", methods=["GET"])
def api_get_notes():
    """API: Получить все заметки"""
    notes = Note.get_all()
    return jsonify([note.to_dict() for note in notes])


@notes_bp.route("/api/notes", methods=["POST"])
def api_create_note():
    """API: Создать новую заметку"""
    data = request.get_json()

    if not data.get("title") or not data.get("content"):
        return jsonify({"error": "title и content обязательны"}), 400

    note = Note(title=data["title"], content=data["content"])
    note.save()

    return jsonify(note.to_dict()), 201


@notes_bp.route("/api/notes/<int:note_id>", methods=["GET"])
def api_get_note(note_id):
    """API: Получить заметку по ID"""
    note = Note.get_by_id(note_id)
    return jsonify(note.to_dict())


@notes_bp.route("/api/notes/<int:note_id>", methods=["PUT"])
def api_update_note(note_id):
    """API: Обновить заметку"""
    note = Note.get_by_id(note_id)
    data = request.get_json()

    if "title" in data:
        note.title = data["title"]
    if "content" in data:
        note.content = data["content"]

    note.save()
    return jsonify(note.to_dict())


@notes_bp.route("/api/notes/<int:note_id>", methods=["DELETE"])
def api_delete_note(note_id):
    """API: Удалить заметку"""
    note = Note.get_by_id(note_id)
    note.delete()
    return "", 204



