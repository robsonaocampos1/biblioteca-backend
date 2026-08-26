"""Rotas de Empréstimo (criar, devolver, listar)."""

from fastapi import APIRouter, Depends, HTTPException, status

from app.api.deps import get_loan_service
from app.models.loan import Loan
from app.schemas.loan import LoanCreate, LoanOut
from app.services.book_service import BookNotFoundError
from app.services.loan_service import InsufficientStockError, LoanAlreadyReturnedError, LoanNotFoundError, LoanService

router = APIRouter(prefix="/loans", tags=["loans"])


def _to_loan_out(loan: Loan) -> LoanOut:
    return LoanOut(
        id=loan.id,
        book_id=loan.book_id,
        student_name=loan.student_name,
        loaned_at=loan.loaned_at,
        returned_at=loan.returned_at,
    )


@router.post("", response_model=LoanOut, status_code=status.HTTP_201_CREATED)
def create_loan(payload: LoanCreate, service: LoanService = Depends(get_loan_service)) -> LoanOut:
    try:
        loan = service.create_loan(payload.book_id, payload.student_name)
    except BookNotFoundError as error:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(error)) from error
    except InsufficientStockError as error:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(error)) from error
    return _to_loan_out(loan)


@router.post("/{loan_id}/return", response_model=LoanOut)
def return_loan(loan_id: int, service: LoanService = Depends(get_loan_service)) -> LoanOut:
    try:
        loan = service.return_loan(loan_id)
    except LoanNotFoundError as error:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(error)) from error
    except LoanAlreadyReturnedError as error:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(error)) from error
    return _to_loan_out(loan)


@router.get("", response_model=list[LoanOut])
def list_loans(service: LoanService = Depends(get_loan_service)) -> list[LoanOut]:
    return [_to_loan_out(loan) for loan in service.list_loans()]
