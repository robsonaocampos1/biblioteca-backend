"""Schemas Pydantic (entrada/saída da API) para Livro."""

from pydantic import BaseModel


class BookCreate(BaseModel):
    title: str
    author: str
    isbn: str
    stock: int


class BookUpdate(BaseModel):
    title: str
    author: str
    isbn: str
    stock: int


class BookOut(BaseModel):
    id: int
    title: str
    author: str
    isbn: str
    stock: int
    available: int
