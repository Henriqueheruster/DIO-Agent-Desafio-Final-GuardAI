"""Valida, com testes simples, se o SQL Injection foi mitigado.

Uso: python verificar.py
Resultado esperado: app.py FALHA nos testes de ataque, app_fixed.py PASSA em todos.
"""
import app
import app_fixed

# (descrição, usuário, senha, o login DEVERIA ser aceito?)
CASOS = [
    ("login legítimo", "maria", "maria123", True),
    ("senha errada", "maria", "errada", False),
    ("entrada com aspas simples (não pode quebrar a consulta)", "o'brien", "x", False),
    ("injeção no campo usuário (comentário SQL)", "admin' --", "qualquer", False),
    ("injeção com condição sempre verdadeira", "x' OR '1'='1", "x' OR '1'='1", False),
]


def rodar(modulo):
    conn = modulo.criar_banco()
    falhas = 0
    for descricao, nome, senha, esperado in CASOS:
        try:
            aceito = modulo.login(conn, nome, senha) is not None
            resultado = "OK " if aceito == esperado else "FALHA"
        except Exception as erro:  # a consulta quebrou: também é um problema
            resultado = f"FALHA (erro: {type(erro).__name__})"
        if resultado.startswith("FALHA"):
            falhas += 1
        print(f"  [{resultado}] {descricao}")
    return falhas


if __name__ == "__main__":
    for nome_modulo, modulo in (("app.py (vulnerável)", app), ("app_fixed.py (corrigido)", app_fixed)):
        print(f"\n{nome_modulo}")
        total = rodar(modulo)
        print(f"  -> {total} falha(s)")
