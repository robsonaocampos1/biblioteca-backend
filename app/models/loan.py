"""Entidade de domínio: Empréstimo."""

from dataclasses import dataclass
from datetime import datetime


@dataclass
class Loan:
    id: int | None
    book_id: int
    student_name: str
    loaned_at: datetime
    returned_at: datetime | None
