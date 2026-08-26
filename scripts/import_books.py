"""Script de importação de livros a partir de um CSV.

Idempotente: rodar o script duas vezes com o mesmo CSV não duplica registros
-- o ISBN é usado como chave natural para decidir entre criar ou atualizar
(upsert).

Formato esperado do CSV (com cabeçalho): title,author,isbn,stock
"""

import argparse
import csv
import sqlite3
from dataclasses import dataclass

from app.core.database import get_connection, init_db
from app.models.book import Book
from app.repositories.book_repository import BookRepository


@dataclass
class ImportSummary:
    created: int
    updated: int


def import_books(csv_path: str, connection: sqlite3.Connection | None = None) -> ImportSummary:
    owns_connection = connection is None
    if connection is None:
        connection = get_connection()

    try:
        book_repository = BookRepository(connection)
        created = 0
        updated = 0

        with open(csv_path, newline="", encoding="utf-8") as csv_file:
            reader = csv.DictReader(csv_file)
            for row in reader:
                isbn = row["isbn"].strip()
                existing = book_repository.get_by_isbn(isbn)

                if existing is None:
                    book_repository.create(
                        Book(
                            id=None,
                            title=row["title"].strip(),
                            author=row["author"].strip(),
                            isbn=isbn,
                            stock=int(row["stock"]),
                        )
                    )
                    created += 1
                else:
                    existing.title = row["title"].strip()
                    existing.author = row["author"].strip()
                    existing.stock = int(row["stock"])
                    book_repository.update(existing)
                    updated += 1

        return ImportSummary(created=created, updated=updated)
    finally:
        if owns_connection:
            connection.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Importa livros de um arquivo CSV para o banco.")
    parser.add_argument("csv_path", help="Caminho do arquivo CSV (colunas: title,author,isbn,stock)")
    args = parser.parse_args()

    init_db()
    summary = import_books(args.csv_path)
    print(f"Importação concluída: {summary.created} livro(s) criado(s), {summary.updated} atualizado(s).")
