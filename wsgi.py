"""
WSGI entry point для production
"""

import sys
from pathlib import Path

# Добавляем src папку в путь поиска модулей
sys.path.insert(0, str(Path(__file__).parent / "src"))

from notes_app import create_app

app = create_app("production")

if __name__ == "__main__":
    app.run()

