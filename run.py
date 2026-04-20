"""
Скрипт для локального запуска приложения
"""

import sys
from pathlib import Path

# Добавляем src папку в путь поиска модулей
sys.path.insert(0, str(Path(__file__).parent / "src"))

from notes_app import create_app

if __name__ == "__main__":
    app = create_app()
    print("🚀 Запуск Notes App...")
    print("📍 Приложение доступно по адресу: http://localhost:5000")
    app.run(debug=True, host="0.0.0.0", port=5000)

