"""
Точка входа для запуска приложения
"""

import sys
from pathlib import Path

# Добавляем папку src в путь поиска модулей
sys.path.insert(0, str(Path(__file__).parent / "src"))

from notes_app import create_app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)

