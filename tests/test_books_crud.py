"""Testes do CRUD de Livro."""

from app.models.book import Book


def test_create_and_get_book(book_repository, book):
    fetched = book_repository.get_by_id(book.id)

    assert fetched is not None
    assert fetched.id == book.id
    assert fetched.title == "Dom Casmurro"
    assert fetched.author == "Machado de Assis"
    assert fetched.isbn == "978-85-000-0001"
    assert fetched.stock == 3


def test_list_books(book_repository, book):
    another = book_repository.create(
        Book(id=None, title="O Cortiço", author="Aluísio Azevedo", isbn="978-85-000-0002", stock=1)
    )

    books = book_repository.list_all()

    assert [b.id for b in books] == [book.id, another.id]


def test_update_book(book_repository, book):
    book.title = "Dom Casmurro (2ª edição)"
    book.stock = 10

    updated = book_repository.update(book)
    fetched = book_repository.get_by_id(book.id)

    assert updated.title == "Dom Casmurro (2ª edição)"
    assert fetched.title == "Dom Casmurro (2ª edição)"
    assert fetched.stock == 10


def test_delete_book(book_repository, book):
    book_repository.delete(book.id)

    assert book_repository.get_by_id(book.id) is None


def test_get_by_id_returns_none_when_not_found(book_repository):
    assert book_repository.get_by_id(999) is None
