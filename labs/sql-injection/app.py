"""Laboratório DIO Agent: login VULNERÁVEL a SQL Injection.

ATENÇÃO: este código é vulnerável DE PROPÓSITO, para estudo em ambiente local.
Nunca use este padrão em um sistema real.

Uso: python app.py
"""
import sqlite3


def criar_banco():
    """Cria um banco em memória com dois usuários de exemplo."""
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE usuarios (id INTEGER PRIMARY KEY, nome TEXT, senha TEXT)")
    conn.execute("INSERT INTO usuarios (nome, senha) VALUES ('admin', 'S3nh@-do-admin')")
    conn.execute("INSERT INTO usuarios (nome, senha) VALUES ('maria', 'maria123')")
    conn.commit()
    return conn


def login(conn, nome, senha):
    # Monta o SQL juntando o texto digitado pela pessoa.
    query = f"SELECT id, nome FROM usuarios WHERE nome = '{nome}' AND senha = '{senha}'"
    return conn.execute(query).fetchone()


if __name__ == "__main__":
    conn = criar_banco()
    nome = input("Usuário: ")
    senha = input("Senha: ")
    usuario = login(conn, nome, senha)
    if usuario:
        print(f"Bem-vindo, {usuario[1]}!")
    else:
        print("Usuário ou senha inválidos.")
