"""Laboratório DIO Agent: versão CORRIGIDA do login.

Duas correções em relação ao app.py:
1. Consulta parametrizada: o banco trata a entrada como DADO, nunca como SQL.
2. Senhas guardadas como hash com sal (scrypt), não em texto puro.

Uso: python app_fixed.py
"""
import hashlib
import hmac
import os
import sqlite3


def gerar_hash(senha, sal=None):
    sal = sal or os.urandom(16)
    hash_ = hashlib.scrypt(senha.encode(), salt=sal, n=2**14, r=8, p=1)
    return sal.hex() + ":" + hash_.hex()


def conferir_senha(senha, guardado):
    sal_hex, hash_hex = guardado.split(":")
    candidato = hashlib.scrypt(senha.encode(), salt=bytes.fromhex(sal_hex), n=2**14, r=8, p=1)
    return hmac.compare_digest(candidato.hex(), hash_hex)


def criar_banco():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE usuarios (id INTEGER PRIMARY KEY, nome TEXT UNIQUE, senha_hash TEXT)")
    conn.execute("INSERT INTO usuarios (nome, senha_hash) VALUES (?, ?)", ("admin", gerar_hash("S3nh@-do-admin")))
    conn.execute("INSERT INTO usuarios (nome, senha_hash) VALUES (?, ?)", ("maria", gerar_hash("maria123")))
    conn.commit()
    return conn


def login(conn, nome, senha):
    # Os "?" são parâmetros: o valor digitado nunca vira parte do comando SQL.
    linha = conn.execute("SELECT id, nome, senha_hash FROM usuarios WHERE nome = ?", (nome,)).fetchone()
    if linha and conferir_senha(senha, linha[2]):
        return linha[0], linha[1]
    return None


if __name__ == "__main__":
    conn = criar_banco()
    nome = input("Usuário: ")
    senha = input("Senha: ")
    usuario = login(conn, nome, senha)
    print(f"Bem-vindo, {usuario[1]}!" if usuario else "Usuário ou senha inválidos.")
