"""Repositório de Empréstimo: todo o SQL de acesso à tabela loans vive aqui.

Todas as queries devem usar parâmetros (placeholders), nunca concatenação
de strings com dados de entrada, para evitar SQL injection.
"""

import sqlite3
from datetime import datetime

from app.models.loan import Loan


class LoanRepository:
    def __init__(self, connection: sqlite3.Connection):
        self._connection = connection

    def create(self, loan: Loan) -> Loan:
        cursor = self._connection.execute(
            "INSERT INTO loans (book_id, student_name, loaned_at, returned_at) VALUES (?, ?, ?, ?)",
            (loan.book_id, loan.student_name, loan.loaned_at.isoformat(), None),
        )
        self._connection.commit()
        loan.id = cursor.lastrowid
        return loan

    def get_by_id(self, loan_id: int) -> Loan | None:
        row = self._connection.execute(
            "SELECT id, book_id, student_name, loaned_at, returned_at FROM loans WHERE id = ?",
            (loan_id,),
        ).fetchone()
        return self._row_to_loan(row) if row is not None else None

    def list_all(self) -> list[Loan]:
        rows = self._connection.execute(
            "SELECT id, book_id, student_name, loaned_at, returned_at FROM loans ORDER BY id"
        ).fetchall()
        return [self._row_to_loan(row) for row in rows]

    def mark_returned(self, loan_id: int) -> Loan:
        returned_at = datetime.now()
        self._connection.execute(
            "UPDATE loans SET returned_at = ? WHERE id = ?",
            (returned_at.isoformat(), loan_id),
        )
        self._connection.commit()
        return self.get_by_id(loan_id)

    @staticmethod
    def _row_to_loan(row: sqlite3.Row) -> Loan:
        return Loan(
            id=row["id"],
            book_id=row["book_id"],
            student_name=row["student_name"],
            loaned_at=datetime.fromisoformat(row["loaned_at"]),
            returned_at=datetime.fromisoformat(row["returned_at"]) if row["returned_at"] else None,
        )
