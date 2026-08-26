"""Fixtures compartilhadas dos testes: conexão SQLite isolada em memória."""

import sqlite3

import pytest

from app.core.database import _SCHEMA
from app.models.book import Book
from app.repositories.book_repository import BookRepository


@pytest.fixture
def connection():
    conn = sqlite3.connect(":memory:")
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    conn.executescript(_SCHEMA)
    yield conn
    conn.close()


@pytest.fixture
def book_repository(connection):
    return BookRepository(connection)


@pytest.fixture
def book(book_repository):
    return book_repository.create(
        Book(id=None, title="Dom Casmurro", author="Machado de Assis", isbn="978-85-000-0001", stock=3)
    )
