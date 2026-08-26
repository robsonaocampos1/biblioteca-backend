"""Entidade de domínio: Livro."""

from dataclasses import dataclass


@dataclass
class Book:
    id: int | None
    title: str
    author: str
    isbn: str
    stock: int
