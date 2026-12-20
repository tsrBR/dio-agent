"""Demonstração local e intencionalmente vulnerável. SQLite em memória."""
import sqlite3


def criar_banco():
    conexao = sqlite3.connect(":memory:")
    conexao.execute("CREATE TABLE usuarios (id INTEGER PRIMARY KEY, username TEXT, password TEXT)")
    conexao.execute("INSERT INTO usuarios (username, password) VALUES ('aluno', 'senha123')")
    return conexao


def autenticar(conexao, username, password):
    # VULNERÁVEL: entrada é concatenada diretamente na instrução SQL.
    sql = (
        "SELECT id, username FROM usuarios "
        f"WHERE username = '{username}' AND password = '{password}'"
    )
    print("[DEBUG - demonstração] SQL montado:", sql)
    return conexao.execute(sql).fetchone()


if __name__ == "__main__":
    db = criar_banco()
    usuario = input("Usuário de laboratório: ")
    senha = input("Senha de laboratório: ")
    print("Resultado:", autenticar(db, usuario, senha))
