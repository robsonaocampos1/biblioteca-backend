"""Rotas de Empréstimo (criar, devolver, listar)."""

from fastapi import APIRouter

from app.schemas.loan import LoanCreate, LoanOut

router = APIRouter(prefix="/loans", tags=["loans"])


@router.post("", response_model=LoanOut)
def create_loan(payload: LoanCreate) -> LoanOut:
    raise NotImplementedError


@router.post("/{loan_id}/return", response_model=LoanOut)
def return_loan(loan_id: int) -> LoanOut:
    raise NotImplementedError


@router.get("", response_model=list[LoanOut])
def list_loans() -> list[LoanOut]:
    raise NotImplementedError
