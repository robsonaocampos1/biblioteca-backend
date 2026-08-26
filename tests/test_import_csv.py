"""Teste do script de importação de CSV: idempotência."""

import csv

from scripts.import_books import import_books

ROWS = [
    {"title": "Dom Casmurro", "author": "Machado de Assis", "isbn": "978-85-000-0001", "stock": "5"},
    {"title": "O Cortiço", "author": "Aluísio Azevedo", "isbn": "978-85-000-0002", "stock": "3"},
]


def _write_csv(path, rows):
    with open(path, "w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=["title", "author", "isbn", "stock"])
        writer.writeheader()
        writer.writerows(rows)


def test_import_twice_does_not_duplicate(connection, book_repository, tmp_path):
    csv_path = tmp_path / "books.csv"
    _write_csv(csv_path, ROWS)

    first_summary = import_books(str(csv_path), connection=connection)
    assert first_summary.created == len(ROWS)
    assert first_summary.updated == 0
    assert len(book_repository.list_all()) == len(ROWS)

    second_summary = import_books(str(csv_path), connection=connection)
    assert second_summary.created == 0
    assert second_summary.updated == len(ROWS)
    assert len(book_repository.list_all()) == len(ROWS)


def test_import_updates_existing_book_by_isbn(connection, book_repository, tmp_path):
    csv_path = tmp_path / "books.csv"
    _write_csv(csv_path, ROWS)
    import_books(str(csv_path), connection=connection)

    updated_rows = [{**ROWS[0], "stock": "99"}, ROWS[1]]
    _write_csv(csv_path, updated_rows)
    import_books(str(csv_path), connection=connection)

    book = book_repository.get_by_isbn(ROWS[0]["isbn"])
    assert book.stock == 99
