"""Dependências de injeção do FastAPI: conexão de banco, repositories e services."""

import sqlite3
from typing import Iterator

from fastapi import Depends

from app.core.database import get_connection
from app.repositories.book_repository import BookRepository
from app.repositories.loan_repository import LoanRepository
from app.services.book_service import BookService
from app.services.loan_service import LoanService


def get_db_connection() -> Iterator[sqlite3.Connection]:
    connection = get_connection()
    try:
        yield connection
    finally:
        connection.close()


def get_book_repository(connection: sqlite3.Connection = Depends(get_db_connection)) -> BookRepository:
    return BookRepository(connection)


def get_loan_repository(connection: sqlite3.Connection = Depends(get_db_connection)) -> LoanRepository:
    return LoanRepository(connection)


def get_book_service(book_repository: BookRepository = Depends(get_book_repository)) -> BookService:
    return BookService(book_repository)


def get_loan_service(
    loan_repository: LoanRepository = Depends(get_loan_repository),
    book_repository: BookRepository = Depends(get_book_repository),
) -> LoanService:
    return LoanService(loan_repository, book_repository)
