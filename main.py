import logging

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from mysql.connector import Error as MySQLError

from database import executar_sql


app = FastAPI(title="API PetSchool")


@app.exception_handler(MySQLError)
def erro_de_banco(request: Request, exc: MySQLError):
    logging.getLogger("uvicorn.error").error("Erro no MySQL: %s", exc)
    return JSONResponse(
        status_code=500,
        content={"detail": "Não foi possível acessar o banco de dados."},
    )


@app.get("/listartutores")
def listar_tutores():
    sql = "SELECT id, nome FROM tutores ORDER BY id"
    tutores = executar_sql(sql)

    return {
        "dados": tutores,
        "didatica": {"sql": sql, "parametros": []},
    }


@app.get("/listarpets")
def listar_pets():
    sql = "SELECT id, nome, especie, tutor_id FROM pets ORDER BY id"
    pets = executar_sql(sql)

    return {
        "dados": pets,
        "didatica": {"sql": sql, "parametros": []},
    }


@app.get("/consultartutor/{id}")
def consultar_tutor(id: int):
    sql = "SELECT id, nome FROM tutores WHERE id = %s"
    tutores = executar_sql(sql, (id,))

    if not tutores:
        raise HTTPException(status_code=404, detail="Tutor não encontrado")

    return {
        "dados": tutores[0],
        "didatica": {"sql": sql, "parametros": [id]},
    }


@app.get("/consultarpet/{id}")
def consultar_pet(id: int):
    sql = "SELECT id, nome, especie, tutor_id FROM pets WHERE id = %s"
    pets = executar_sql(sql, (id,))

    if not pets:
        raise HTTPException(status_code=404, detail="Pet não encontrado")

    return {
        "dados": pets[0],
        "didatica": {"sql": sql, "parametros": [id]},
    }