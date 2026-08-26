# biblioteca-backend

API para uma escola que precisa controlar seus livros e os empréstimos para alunos.

## Stack

- Python + [FastAPI](https://fastapi.tiangolo.com/)
- SQLite, acessado com SQL puro (sem ORM), via `sqlite3` da biblioteca padrão
- [Pydantic](https://docs.pydantic.dev/) para validação de entrada/saída
- [pytest](https://docs.pytest.org/) para os testes

Arquitetura em camadas (API → Service → Repository). Detalhes das decisões técnicas em [DECISIONS.md](DECISIONS.md).

## Como rodar

### 1. Instalar as dependências

```bash
python -m venv .venv
.venv\Scripts\activate   # Windows
# source .venv/bin/activate   # Linux/Mac
pip install -r requirements.txt
```

### 2. Rodar a API

```bash
uvicorn app.main:app --reload
```

A API sobe em `http://127.0.0.1:8000`. O banco SQLite (`data/biblioteca.db`) e as tabelas são criados automaticamente no startup.

Documentação interativa (Swagger): `http://127.0.0.1:8000/docs`

### 3. Rodar os testes

```bash
pytest -v
```

Os testes usam um banco SQLite em memória, isolado do banco real — não é preciso rodar a API antes.

### 4. Rodar o script de importação de CSV

```bash
python -m scripts.import_books data/books_sample.csv
```

O CSV precisa ter as colunas `title,author,isbn,stock`. Um exemplo está em [data/books_sample.csv](data/books_sample.csv).

O script é idempotente: rodar duas vezes com o mesmo arquivo não duplica livros — o ISBN é usado como chave para decidir entre criar ou atualizar.

## Endpoints principais

| Método | Rota | Descrição |
|---|---|---|
| `POST` | `/books` | Cria um livro |
| `GET` | `/books` | Lista livros (com quantidade disponível) |
| `GET` | `/books/{id}` | Busca um livro |
| `PUT` | `/books/{id}` | Atualiza um livro |
| `DELETE` | `/books/{id}` | Remove um livro (bloqueado se já teve empréstimo) |
| `POST` | `/loans` | Registra um empréstimo (falha se não houver estoque disponível) |
| `POST` | `/loans/{id}/return` | Registra a devolução de um empréstimo |
| `GET` | `/loans` | Lista empréstimos |

Lista completa e testável em `/docs`.

## Uso de IA

Este projeto foi desenvolvido com apoio de IA (Claude Code). Ver [DECISIONS.md](DECISIONS.md) para o detalhamento de quais decisões foram do candidato e quais foram sugestões da IA.
