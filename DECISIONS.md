# DECISIONS.md

Registro das decisões técnicas do projeto e do uso de ferramentas de IA no desenvolvimento, conforme exigido pelo desafio.

> Este arquivo é atualizado incrementalmente conforme as decisões são tomadas ao longo do desenvolvimento.

## Ferramentas de IA utilizadas

*(a preencher)*

## Decisões técnicas

- **Orientação a objetos**: organização do código em classes (ex.: modelos de domínio, repositórios, serviços) em vez de funções soltas.
- **Tipagem com Pydantic**: schemas de entrada/saída da API e validação de dados via modelos Pydantic.
- **Arquitetura em camadas**: separação simples entre camada de API (rotas), camada de serviço/regra de negócio e camada de acesso a dados — sem introduzir complexidade além do necessário para o escopo do desafio.
- **Documentação via Swagger**: aproveitar a geração automática de documentação OpenAPI/Swagger do FastAPI.
- **SQL puro (sem ORM)**: acesso ao banco via SQL escrito à mão, sem ORM. Uso obrigatório de queries parametrizadas (placeholders `?`/`:param`) em todo acesso ao banco, nunca concatenação/interpolação de strings com dados de entrada, para evitar SQL injection.
- **Padrão Repository**: a camada de acesso a dados (SQL puro) é encapsulada em repositórios (um por entidade/agregado), isolando o resto da aplicação dos detalhes de SQL.
- **Gerenciamento de dependências com pip**: uso de `pip` + `requirements.txt` (com ambiente virtual `venv`), sem Poetry/uv.
- **Estrutura de pastas**: definida conforme a necessidade do projeto for surgindo, sem seguir um template rígido pré-definido.
- **Camada de Service**: entre a rota (FastAPI) e o Repository, uma camada de serviço concentra a regra de negócio (ex.: validar estoque disponível antes de emprestar, orquestrar devolução), mantendo as rotas finas e os repositórios livres de regra de negócio. Fecha a arquitetura em 3 camadas: API → Service → Repository.
- **Escopo dos extras opcionais do desafio**: paginação/ordenação, autenticação, Docker Compose e endpoint de relatório ficam fora do escopo desta entrega. O deploy público foi incluído posteriormente (ver item abaixo).
- **Deploy no Railway**: `Procfile` com `uvicorn app.main:app --host 0.0.0.0 --port $PORT`, detectado automaticamente pelo Nixpacks do Railway. Sem variáveis de ambiente obrigatórias. O armazenamento do Railway é efêmero por padrão — o SQLite é recriado a cada deploy; persistência real exigiria um Volume, fora do escopo desta entrega.
- **Escopo de testes automatizados**: cobrir (1) empréstimo de livro sem estoque disponível (deve falhar com erro claro), (2) devolução de livro, (3) CRUD de cada entidade (livro e empréstimo), e (4) script de importação de CSV (idempotência — rodar duas vezes não duplica dados).
- **Bloqueio de exclusão de livro com histórico de empréstimos**: `DELETE /books/{id}` retorna 409 Conflict se o livro já teve algum empréstimo (ativo ou devolvido), em vez de deixar o SQLite estourar `FOREIGN KEY constraint failed` como erro 500 não tratado. Descoberto durante o teste manual da API e corrigido antes de seguir.
- **Importação de CSV idempotente por ISBN**: `scripts/import_books.py` faz upsert usando o ISBN como chave natural (via `BookRepository.get_by_isbn`) — se o ISBN já existe, atualiza os dados; senão, cria. Recebe uma conexão opcional para ser testável sem depender do banco real. Executado como módulo: `python -m scripts.import_books <csv>`.

## Estrutura de pastas

```
app/
  main.py              # instância FastAPI, inclusão das rotas, docs em /docs
  core/database.py      # conexão com o SQLite
  models/                # entidades de domínio (OO)
  schemas/               # schemas Pydantic (entrada/saída da API)
  repositories/           # SQL puro parametrizado, um repositório por entidade
  services/               # regra de negócio (ex.: regra de estoque)
  api/                    # rotas FastAPI
scripts/
  import_books.py        # importação idempotente de CSV
tests/                   # pytest
data/                    # banco SQLite (não versionado)
```

## O que foi ideia do candidato vs. sugestão da IA

| Decisão | Origem |
|---|---|
| Orientação a objetos | Ideia do candidato |
| Tipagem com Pydantic | Ideia do candidato |
| Arquitetura em camadas (simples) | Ideia do candidato |
| Documentação via Swagger | Ideia do candidato |
| SQL puro, com queries parametrizadas contra SQL injection | Ideia do candidato |
| Padrão Repository para encapsular o SQL | Ideia do candidato |
| Gerenciamento de dependências com pip | Ideia do candidato |
| Estrutura de pastas conforme necessidade | Ideia do candidato |
| Camada de Service (regra de negócio entre API e Repository) | Sugestão da IA |
| Extras opcionais fora do escopo (exceto deploy) | Ideia do candidato |
| Deploy no Railway via Procfile | Ideia do candidato |
| Escopo de testes: empréstimo sem estoque, devolução, CRUD de cada entidade, importação CSV idempotente | Ideia do candidato |
| Bloqueio de exclusão de livro com histórico de empréstimos (409 em vez de erro 500) | Sugestão da IA |
| Importação de CSV idempotente por ISBN (upsert) | Ideia do candidato |
