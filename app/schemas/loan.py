"""Schemas Pydantic (entrada/saída da API) para Empréstimo."""

from datetime import datetime

from pydantic import BaseModel


class LoanCreate(BaseModel):
    book_id: int
    student_name: str


class LoanOut(BaseModel):
    id: int
    book_id: int
    student_name: str
    loaned_at: datetime
    returned_at: datetime | None
