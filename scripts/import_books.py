"""Script de importação de livros a partir de um CSV.

Deve ser idempotente: rodar o script duas vezes com o mesmo CSV não pode
duplicar registros (usar o ISBN como chave natural para upsert).
"""

import argparse


def import_books(csv_path: str) -> None:
    raise NotImplementedError


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Importa livros de um arquivo CSV para o banco.")
    parser.add_argument("csv_path", help="Caminho do arquivo CSV")
    args = parser.parse_args()
    import_books(args.csv_path)
