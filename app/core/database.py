"""Conexão com o banco SQLite (SQL puro, sem ORM)."""

import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent.parent / "data" / "biblioteca.db"


def get_connection() -> sqlite3.Connection:
    raise NotImplementedError


def init_db() -> None:
    raise NotImplementedError
