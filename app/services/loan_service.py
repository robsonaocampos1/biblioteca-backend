"""Regras de negócio relacionadas a Empréstimo, incluindo a regra de estoque."""

from app.models.loan import Loan
from app.repositories.book_repository import BookRepository
from app.repositories.loan_repository import LoanRepository


class InsufficientStockError(Exception):
    """Levantada ao tentar emprestar um livro sem estoque disponível."""


class LoanService:
    def __init__(self, loan_repository: LoanRepository, book_repository: BookRepository):
        self._loan_repository = loan_repository
        self._book_repository = book_repository

    def create_loan(self, book_id: int, student_name: str) -> Loan:
        raise NotImplementedError

    def return_loan(self, loan_id: int) -> Loan:
        raise NotImplementedError

    def list_loans(self) -> list[Loan]:
        raise NotImplementedError
