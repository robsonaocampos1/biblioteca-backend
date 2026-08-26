"""Regras de negócio relacionadas a Livro."""

from app.models.book import Book
from app.repositories.book_repository import BookRepository


class BookNotFoundError(Exception):
    """Levantada quando um livro não é encontrado pelo id."""


class BookHasLoansError(Exception):
    """Levantada ao tentar excluir um livro que possui histórico de empréstimos."""


class BookService:
    def __init__(self, book_repository: BookRepository):
        self._book_repository = book_repository

    def create_book(self, book: Book) -> Book:
        return self._book_repository.create(book)

    def get_book(self, book_id: int) -> Book:
        book = self._book_repository.get_by_id(book_id)
        if book is None:
            raise BookNotFoundError(f"Livro {book_id} não encontrado.")
        return book

    def list_books(self) -> list[Book]:
        return self._book_repository.list_all()

    def update_book(self, book_id: int, book: Book) -> Book:
        self.get_book(book_id)
        book.id = book_id
        return self._book_repository.update(book)

    def delete_book(self, book_id: int) -> None:
        self.get_book(book_id)
        if self._book_repository.has_loan_history(book_id):
            raise BookHasLoansError(f"Livro {book_id} possui histórico de empréstimos e não pode ser excluído.")
        self._book_repository.delete(book_id)

    def get_available_stock(self, book_id: int) -> int:
        book = self.get_book(book_id)
        active_loans = self._book_repository.get_active_loans_count(book_id)
        return book.stock - active_loans
