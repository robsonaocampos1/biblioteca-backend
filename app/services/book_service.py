"""Regras de negócio relacionadas a Livro."""

from app.models.book import Book
from app.repositories.book_repository import BookRepository


class BookService:
    def __init__(self, book_repository: BookRepository):
        self._book_repository = book_repository

    def create_book(self, book: Book) -> Book:
        raise NotImplementedError

    def get_book(self, book_id: int) -> Book:
        raise NotImplementedError

    def list_books(self) -> list[Book]:
        raise NotImplementedError

    def update_book(self, book_id: int, book: Book) -> Book:
        raise NotImplementedError

    def delete_book(self, book_id: int) -> None:
        raise NotImplementedError
