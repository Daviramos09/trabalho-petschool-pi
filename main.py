import logging

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from mysql.connector import Error as MySQLError
from mysql.connector import IntegrityError
from pydantic import BaseModel, Field

from database import executar_insert, executar_sql


app = FastAPI(title="API PetSchool")


class TutorEntrada(BaseModel):
    nome: str = Field(min_length=1, max_length=100)


class PetEntrada(BaseModel):
    nome: str = Field(min_length=1, max_length=100)
    especie: str = Field(min_length=1, max_length=50)
    tutor_id: int = Field(gt=0)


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


@app.post("/criartutor", status_code=201)
def criar_tutor(tutor: TutorEntrada):
    sql = "INSERT INTO tutores (nome) VALUES (%s)"
    novo_id = executar_insert(sql, (tutor.nome,))

    return {"dados": {"id": novo_id, "nome": tutor.nome}}


@app.post("/criarpet", status_code=201)
def criar_pet(pet: PetEntrada):
    sql = "INSERT INTO pets (nome, especie, tutor_id) VALUES (%s, %s, %s)"

    try:
        novo_id = executar_insert(sql, (pet.nome, pet.especie, pet.tutor_id))
    except IntegrityError as erro:
        if erro.errno == 1452:
            raise HTTPException(
                status_code=404,
                detail="Tutor não encontrado. Confira o tutor_id informado.",
            ) from erro
        raise

    return {
        "dados": {
            "id": novo_id,
            "nome": pet.nome,
            "especie": pet.especie,
            "tutor_id": pet.tutor_id,
        }
    }