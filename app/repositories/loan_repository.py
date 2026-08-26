"""Repositório de Empréstimo: todo o SQL de acesso à tabela loans vive aqui.

Todas as queries devem usar parâmetros (placeholders), nunca concatenação
de strings com dados de entrada, para evitar SQL injection.
"""

import sqlite3

from app.models.loan import Loan


class LoanRepository:
    def __init__(self, connection: sqlite3.Connection):
        self._connection = connection

    def create(self, loan: Loan) -> Loan:
        raise NotImplementedError

    def get_by_id(self, loan_id: int) -> Loan | None:
        raise NotImplementedError

    def list_all(self) -> list[Loan]:
        raise NotImplementedError

    def mark_returned(self, loan_id: int) -> Loan:
        raise NotImplementedError
