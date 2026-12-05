import os
from pathlib import Path

import mysql.connector
from dotenv import load_dotenv


load_dotenv(Path(__file__).with_name(".env"))


def abrir_conexao():
    return mysql.connector.connect(
        host=os.environ["DB_HOST"],
        port=int(os.environ["DB_PORT"]),
        database=os.environ["DB_NAME"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
    )


def executar_sql(sql, parametros=()):
    conexao = abrir_conexao()
    try:
        with conexao.cursor(dictionary=True) as cursor:
            cursor.execute(sql, parametros)
            return cursor.fetchall()
    finally:
        conexao.close()


def executar_insert(sql, parametros):
    conexao = abrir_conexao()
    try:
        with conexao.cursor() as cursor:
            cursor.execute(sql, parametros)
            novo_id = cursor.lastrowid
            conexao.commit()
            return novo_id
    finally:
        conexao.close()