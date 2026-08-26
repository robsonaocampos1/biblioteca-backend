"""Rotas de Livro (CRUD)."""

from fastapi import APIRouter, Depends, HTTPException, Response, status

from app.api.deps import get_book_service
from app.models.book import Book
from app.schemas.book import BookCreate, BookOut, BookUpdate
from app.services.book_service import BookHasLoansError, BookNotFoundError, BookService

router = APIRouter(prefix="/books", tags=["books"])


def _to_book_out(book: Book, available: int) -> BookOut:
    return BookOut(
        id=book.id,
        title=book.title,
        author=book.author,
        isbn=book.isbn,
        stock=book.stock,
        available=available,
    )


@router.post("", response_model=BookOut, status_code=status.HTTP_201_CREATED)
def create_book(payload: BookCreate, service: BookService = Depends(get_book_service)) -> BookOut:
    book = service.create_book(Book(id=None, title=payload.title, author=payload.author, isbn=payload.isbn, stock=payload.stock))
    return _to_book_out(book, available=service.get_available_stock(book.id))


@router.get("", response_model=list[BookOut])
def list_books(service: BookService = Depends(get_book_service)) -> list[BookOut]:
    return [_to_book_out(book, available=service.get_available_stock(book.id)) for book in service.list_books()]


@router.get("/{book_id}", response_model=BookOut)
def get_book(book_id: int, service: BookService = Depends(get_book_service)) -> BookOut:
    try:
        book = service.get_book(book_id)
    except BookNotFoundError as error:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(error)) from error
    return _to_book_out(book, available=service.get_available_stock(book.id))


@router.put("/{book_id}", response_model=BookOut)
def update_book(book_id: int, payload: BookUpdate, service: BookService = Depends(get_book_service)) -> BookOut:
    try:
        book = service.update_book(
            book_id, Book(id=book_id, title=payload.title, author=payload.author, isbn=payload.isbn, stock=payload.stock)
        )
    except BookNotFoundError as error:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(error)) from error
    return _to_book_out(book, available=service.get_available_stock(book.id))


@router.delete("/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_book(book_id: int, service: BookService = Depends(get_book_service)) -> Response:
    try:
        service.delete_book(book_id)
    except BookNotFoundError as error:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(error)) from error
    except BookHasLoansError as error:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(error)) from error
    return Response(status_code=status.HTTP_204_NO_CONTENT)
