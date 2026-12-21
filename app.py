import getpass
import hashlib
import hmac
import os
import secrets
import sqlite3
from contextlib import closing
from pathlib import Path


DB_PATH = Path(os.environ.get("DIO_AGENT_DB_PATH", Path(__file__).with_name("usuarios.db")))
ITERACOES_HASH = 600_000


def inicializar_banco(caminho=DB_PATH):
    with closing(sqlite3.connect(caminho)) as conexao:
        with conexao:
            conexao.execute(
                """
                CREATE TABLE IF NOT EXISTS usuarios (
                    usuario TEXT PRIMARY KEY,
                    sal TEXT NOT NULL,
                    senha_hash TEXT NOT NULL
                )
                """
            )


def registrar_usuario(usuario, senha, caminho=DB_PATH):
    if not usuario or not senha:
        return False

    sal = secrets.token_bytes(16)
    senha_hash = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), sal, ITERACOES_HASH
    )

    inicializar_banco(caminho)
    try:
        with closing(sqlite3.connect(caminho)) as conexao:
            with conexao:
                conexao.execute(
                    "INSERT INTO usuarios (usuario, sal, senha_hash) VALUES (?, ?, ?)",
                    (usuario, sal.hex(), senha_hash.hex()),
                )
        return True
    except sqlite3.IntegrityError:
        return False


def login(usuario, senha, caminho=DB_PATH):
    inicializar_banco(caminho)
    with closing(sqlite3.connect(caminho)) as conexao:
        resultado = conexao.execute(
            "SELECT sal, senha_hash FROM usuarios WHERE usuario = ?",
            (usuario,),
        ).fetchone()

    if resultado is None:
        return False

    sal = bytes.fromhex(resultado[0])
    hash_armazenado = bytes.fromhex(resultado[1])
    hash_informado = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), sal, ITERACOES_HASH
    )
    return hmac.compare_digest(hash_informado, hash_armazenado)


if __name__ == "__main__":
    inicializar_banco()
    opcao = input("1 - Criar conta | 2 - Entrar: ").strip()
    usuario = input("Usuário: ").strip()
    senha = getpass.getpass("Senha: ")

    if opcao == "1":
        if registrar_usuario(usuario, senha):
            print("Conta criada.")
        else:
            print("Não foi possível criar a conta.")
    elif opcao == "2":
        print("Acesso permitido." if login(usuario, senha) else "Credenciais inválidas.")
    else:
        print("Opção inválida.")
