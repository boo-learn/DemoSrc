"""
Вспомогательные функции
"""

from datetime import datetime


def format_datetime(dt, format="%d.%m.%Y %H:%M"):
    """
    Форматировать datetime в русский формат

    Args:
        dt: datetime объект
        format: Формат для форматирования

    Returns:
        Отформатированная строка даты
    """
    if not dt:
        return ""
    return dt.strftime(format)


def truncate_text(text, length=100):
    """
    Обрезать текст до указанной длины

    Args:
        text: Текст для обрезания
        length: Максимальная длина

    Returns:
        Обрезанный текст с многоточием
    """
    if len(text) > length:
        return text[:length] + "..."
    return text

