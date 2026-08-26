"""Regras de negócio relacionadas a Empréstimo, incluindo a regra de estoque."""

from datetime import datetime

from app.models.loan import Loan
from app.repositories.book_repository import BookRepository
from app.repositories.loan_repository import LoanRepository
from app.services.book_service import BookNotFoundError


class InsufficientStockError(Exception):
    """Levantada ao tentar emprestar um livro sem estoque disponível."""


class LoanNotFoundError(Exception):
    """Levantada quando um empréstimo não é encontrado pelo id."""


class LoanAlreadyReturnedError(Exception):
    """Levantada ao tentar devolver um empréstimo que já foi devolvido."""


class LoanService:
    def __init__(self, loan_repository: LoanRepository, book_repository: BookRepository):
        self._loan_repository = loan_repository
        self._book_repository = book_repository

    def create_loan(self, book_id: int, student_name: str) -> Loan:
        book = self._book_repository.get_by_id(book_id)
        if book is None:
            raise BookNotFoundError(f"Livro {book_id} não encontrado.")

        active_loans = self._book_repository.get_active_loans_count(book_id)
        available = book.stock - active_loans
        if available <= 0:
            raise InsufficientStockError(f"Livro '{book.title}' sem estoque disponível para empréstimo.")

        loan = Loan(id=None, book_id=book_id, student_name=student_name, loaned_at=datetime.now(), returned_at=None)
        return self._loan_repository.create(loan)

    def return_loan(self, loan_id: int) -> Loan:
        loan = self._loan_repository.get_by_id(loan_id)
        if loan is None:
            raise LoanNotFoundError(f"Empréstimo {loan_id} não encontrado.")
        if loan.returned_at is not None:
            raise LoanAlreadyReturnedError(f"Empréstimo {loan_id} já foi devolvido.")

        return self._loan_repository.mark_returned(loan_id)

    def list_loans(self) -> list[Loan]:
        return self._loan_repository.list_all()
