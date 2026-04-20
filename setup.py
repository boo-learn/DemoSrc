"""
Конфигурация для установки пакета
"""

from setuptools import setup, find_packages
from pathlib import Path

# Прочитаем README
this_directory = Path(__file__).parent
long_description = (this_directory / "README.md").read_text(encoding="utf-8")

setup(
    name="notes-app-src-layout",
    version="0.1.0",
    author="Demo Author",
    description="Demo Flask project showcasing Src Layout structure",
    long_description=long_description,
    long_description_content_type="text/markdown",
    package_dir={"": "src"},
    packages=find_packages(where="src"),
    package_data={
        "notes_app": [
            "templates/*.html",
            "static/css/*.css",
            "static/js/*.js",
        ]
    },
    python_requires=">=3.7",
    install_requires=[
        "flask>=2.3.0",
        "flask-sqlalchemy>=3.0.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "pytest-cov>=4.0.0",
        ],
    },
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Internet :: WWW/HTTP :: Dynamic Content",
    ],
    entry_points={
        "console_scripts": [
            "notes-app=notes_app.main:main",
        ],
    },
)

