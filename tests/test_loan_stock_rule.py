"""Teste da regra de negócio: não é possível emprestar livro sem estoque disponível."""

import pytest

from app.repositories.loan_repository import LoanRepository
from app.services.book_service import BookService
from app.services.loan_service import InsufficientStockError, LoanService


@pytest.fixture
def loan_service(connection, book_repository):
    return LoanService(LoanRepository(connection), book_repository)


@pytest.fixture
def book_service(book_repository):
    return BookService(book_repository)


def test_loan_fails_when_no_stock_available(loan_service, book):
    for student in range(book.stock):
        loan_service.create_loan(book.id, f"Aluno {student}")

    with pytest.raises(InsufficientStockError):
        loan_service.create_loan(book.id, "Aluno sem sorte")


def test_book_return_restores_availability(loan_service, book_service, book):
    loans = [loan_service.create_loan(book.id, f"Aluno {student}") for student in range(book.stock)]
    assert book_service.get_available_stock(book.id) == 0

    loan_service.return_loan(loans[0].id)

    assert book_service.get_available_stock(book.id) == 1
    loan_service.create_loan(book.id, "Aluno da fila")
    assert book_service.get_available_stock(book.id) == 0
