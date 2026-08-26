"""Repositório de Livro: todo o SQL de acesso à tabela books vive aqui.

Todas as queries devem usar parâmetros (placeholders), nunca concatenação
de strings com dados de entrada, para evitar SQL injection.
"""

import sqlite3

from app.models.book import Book


class BookRepository:
    def __init__(self, connection: sqlite3.Connection):
        self._connection = connection

    def create(self, book: Book) -> Book:
        raise NotImplementedError

    def get_by_id(self, book_id: int) -> Book | None:
        raise NotImplementedError

    def list_all(self) -> list[Book]:
        raise NotImplementedError

    def update(self, book: Book) -> Book:
        raise NotImplementedError

    def delete(self, book_id: int) -> None:
        raise NotImplementedError

    def get_active_loans_count(self, book_id: int) -> int:
        raise NotImplementedError
