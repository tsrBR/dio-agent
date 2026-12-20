"""Versão corrigida: consulta parametrizada e SQLite em memória."""
import sqlite3


def criar_banco():
    conexao = sqlite3.connect(":memory:")
    conexao.execute("CREATE TABLE usuarios (id INTEGER PRIMARY KEY, username TEXT, password TEXT)")
    conexao.execute("INSERT INTO usuarios (username, password) VALUES ('aluno', 'senha123')")
    return conexao


def autenticar(conexao, username, password):
    sql = "SELECT id, username FROM usuarios WHERE username = ? AND password = ?"
    return conexao.execute(sql, (username, password)).fetchone()


if __name__ == "__main__":
    db = criar_banco()
    usuario = input("Usuário de laboratório: ")
    senha = input("Senha de laboratório: ")
    print("Resultado:", autenticar(db, usuario, senha))
