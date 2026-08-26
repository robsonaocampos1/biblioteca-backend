"""Rotas de Livro (CRUD)."""

from fastapi import APIRouter

from app.schemas.book import BookCreate, BookOut, BookUpdate

router = APIRouter(prefix="/books", tags=["books"])


@router.post("", response_model=BookOut)
def create_book(payload: BookCreate) -> BookOut:
    raise NotImplementedError


@router.get("", response_model=list[BookOut])
def list_books() -> list[BookOut]:
    raise NotImplementedError


@router.get("/{book_id}", response_model=BookOut)
def get_book(book_id: int) -> BookOut:
    raise NotImplementedError


@router.put("/{book_id}", response_model=BookOut)
def update_book(book_id: int, payload: BookUpdate) -> BookOut:
    raise NotImplementedError


@router.delete("/{book_id}")
def delete_book(book_id: int) -> None:
    raise NotImplementedError
