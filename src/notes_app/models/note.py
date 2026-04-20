"""
Модели приложения
"""

from datetime import datetime
from .. import db


class Note(db.Model):
    """Модель заметки"""

    __tablename__ = "notes"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    updated_at = db.Column(
        db.DateTime,
        nullable=False,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )

    def __repr__(self):
        return f"<Note {self.id}: {self.title}>"

    def to_dict(self):
        """Преобразовать модель в словарь"""
        return {
            "id": self.id,
            "title": self.title,
            "content": self.content,
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat(),
        }

    @staticmethod
    def get_all():
        """Получить все заметки"""
        return Note.query.order_by(Note.updated_at.desc()).all()

    @staticmethod
    def get_by_id(note_id):
        """Получить заметку по ID"""
        return Note.query.get_or_404(note_id)

    def save(self):
        """Сохранить заметку в БД"""
        db.session.add(self)
        db.session.commit()

    def delete(self):
        """Удалить заметку из БД"""
        db.session.delete(self)
        db.session.commit()


