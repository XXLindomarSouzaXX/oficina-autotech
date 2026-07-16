import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "oficina.db"


def get_connection():
    conexao = sqlite3.connect(DB_PATH)
    conexao.row_factory = sqlite3.Row
    return conexao


def inicializar_banco():
    with get_connection() as conexao:
        cursor = conexao.cursor()

        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS usuarios (
                codigo INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL UNIQUE,
                senha TEXT NOT NULL
            )
            """
        )

        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS dados (
                codigo INTEGER PRIMARY KEY AUTOINCREMENT,
                cliente TEXT NOT NULL,
                veiculo TEXT NOT NULL,
                placa TEXT NOT NULL,
                servico TEXT NOT NULL
            )
            """
        )

        cursor.execute(
            "INSERT OR IGNORE INTO usuarios (nome, senha) VALUES (?, ?)",
            ("admin", "123"),
        )

        conexao.commit()

    return DB_PATH


def verificar_login(usuario, senha):
    with get_connection() as conexao:
        cursor = conexao.cursor()
        cursor.execute(
            "SELECT codigo FROM usuarios WHERE nome = ? AND senha = ?",
            (usuario, senha),
        )
        return cursor.fetchone() is not None


def cadastrar_usuario(usuario, senha):
    with get_connection() as conexao:
        cursor = conexao.cursor()
        cursor.execute(
            "SELECT codigo FROM usuarios WHERE nome = ?",
            (usuario,),
        )
        if cursor.fetchone():
            return False

        cursor.execute(
            "INSERT INTO usuarios (nome, senha) VALUES (?, ?)",
            (usuario, senha),
        )
        conexao.commit()
        return True


def salvar_cliente(cliente, veiculo, placa, servico):
    with get_connection() as conexao:
        cursor = conexao.cursor()
        cursor.execute(
            "INSERT INTO dados (cliente, veiculo, placa, servico) VALUES (?, ?, ?, ?)",
            (cliente, veiculo, placa, servico),
        )
        conexao.commit()
        return cursor.lastrowid


def pesquisar(termo):
    if not termo:
        return []

    termo_like = f"%{termo}%"

    with get_connection() as conexao:
        cursor = conexao.cursor()
        cursor.execute(
            """
            SELECT codigo, cliente, veiculo, placa, servico
            FROM dados
            WHERE cliente LIKE ?
               OR veiculo LIKE ?
               OR placa LIKE ?
               OR servico LIKE ?
            ORDER BY codigo DESC
            """,
            (termo_like, termo_like, termo_like, termo_like),
        )
        return cursor.fetchall()