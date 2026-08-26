"""Ponto de entrada da aplicação FastAPI.

Documentação Swagger disponível automaticamente em /docs.
"""

from fastapi import FastAPI

from app.api import books, loans
from app.core.database import init_db

app = FastAPI(title="Biblioteca Backend", description="API de acervo de livros escolares e empréstimos.")

app.include_router(books.router)
app.include_router(loans.router)


@app.on_event("startup")
def on_startup() -> None:
    init_db()


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
