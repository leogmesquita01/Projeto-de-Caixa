import sqlite3
from pathlib import Path

NOME_BANCO = "banco.db"

def conectar_banco():
    caminho_banco = Path(__file__).parent / NOME_BANCO
    conexao = sqlite3.connect(caminho_banco)
    cursor = conexao.cursor()
    cursor.execute("PRAGMA foreign_keys = ON;")
    return conexao, cursor

def iniciar_banco():
    conexao, cursor = conectar_banco()
    with open(Path(__file__).parent / "schema.sql", "r", encoding="utf-8") as arquivo:
        schema_sql = arquivo.read()
    cursor.executescript(schema_sql)
    conexao.commit()
    conexao.close()

if __name__ == "__main__":
    iniciar_banco()