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
        cursor = self._connection.execute(
            "INSERT INTO books (title, author, isbn, stock) VALUES (?, ?, ?, ?)",
            (book.title, book.author, book.isbn, book.stock),
        )
        self._connection.commit()
        book.id = cursor.lastrowid
        return book

    def get_by_id(self, book_id: int) -> Book | None:
        row = self._connection.execute(
            "SELECT id, title, author, isbn, stock FROM books WHERE id = ?",
            (book_id,),
        ).fetchone()
        return self._row_to_book(row) if row is not None else None

    def get_by_isbn(self, isbn: str) -> Book | None:
        row = self._connection.execute(
            "SELECT id, title, author, isbn, stock FROM books WHERE isbn = ?",
            (isbn,),
        ).fetchone()
        return self._row_to_book(row) if row is not None else None

    def list_all(self) -> list[Book]:
        rows = self._connection.execute(
            "SELECT id, title, author, isbn, stock FROM books ORDER BY id"
        ).fetchall()
        return [self._row_to_book(row) for row in rows]

    def update(self, book: Book) -> Book:
        self._connection.execute(
            "UPDATE books SET title = ?, author = ?, isbn = ?, stock = ? WHERE id = ?",
            (book.title, book.author, book.isbn, book.stock, book.id),
        )
        self._connection.commit()
        return book

    def delete(self, book_id: int) -> None:
        self._connection.execute("DELETE FROM books WHERE id = ?", (book_id,))
        self._connection.commit()

    def get_active_loans_count(self, book_id: int) -> int:
        row = self._connection.execute(
            "SELECT COUNT(*) AS count FROM loans WHERE book_id = ? AND returned_at IS NULL",
            (book_id,),
        ).fetchone()
        return row["count"]

    def has_loan_history(self, book_id: int) -> bool:
        row = self._connection.execute(
            "SELECT 1 FROM loans WHERE book_id = ? LIMIT 1",
            (book_id,),
        ).fetchone()
        return row is not None

    @staticmethod
    def _row_to_book(row: sqlite3.Row) -> Book:
        return Book(
            id=row["id"],
            title=row["title"],
            author=row["author"],
            isbn=row["isbn"],
            stock=row["stock"],
        )
