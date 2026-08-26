"""Testes do CRUD de Empréstimo."""

from datetime import datetime

from app.models.loan import Loan
from app.repositories.loan_repository import LoanRepository


def test_create_and_get_loan(connection, book):
    loan_repository = LoanRepository(connection)

    loan = loan_repository.create(
        Loan(id=None, book_id=book.id, student_name="Maria", loaned_at=datetime.now(), returned_at=None)
    )
    fetched = loan_repository.get_by_id(loan.id)

    assert fetched is not None
    assert fetched.book_id == book.id
    assert fetched.student_name == "Maria"
    assert fetched.returned_at is None


def test_list_loans(connection, book):
    loan_repository = LoanRepository(connection)

    first = loan_repository.create(
        Loan(id=None, book_id=book.id, student_name="Maria", loaned_at=datetime.now(), returned_at=None)
    )
    second = loan_repository.create(
        Loan(id=None, book_id=book.id, student_name="João", loaned_at=datetime.now(), returned_at=None)
    )

    loans = loan_repository.list_all()

    assert [l.id for l in loans] == [first.id, second.id]


def test_mark_returned(connection, book):
    loan_repository = LoanRepository(connection)

    loan = loan_repository.create(
        Loan(id=None, book_id=book.id, student_name="Maria", loaned_at=datetime.now(), returned_at=None)
    )

    returned = loan_repository.mark_returned(loan.id)

    assert returned.returned_at is not None
    assert loan_repository.get_by_id(loan.id).returned_at is not None


def test_get_by_id_returns_none_when_not_found(connection):
    loan_repository = LoanRepository(connection)

    assert loan_repository.get_by_id(999) is None
