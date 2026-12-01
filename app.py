
from flask import Flask, request

app = Flask(__name__)

# Lista para armazenar os chamados em memoria
chamados = []

# Identificador inicial dos chamados
proximo_id = 1


@app.get("/")
def inicio():
    """Rota inicial da aplicacao"""
    return {
        "mensagem": "API de chamados em funcionamento"
    }


@app.post("/chamados")
def criar_chamado():
    """Cadastra um novo chamado"""

    global proximo_id

    # Recebe os dados enviados no corpo da requisicao
    chamado = request.get_json()

    # Adiciona o identificador e o status inicial
    chamado["id"] = proximo_id
    chamado["status"] = "aberto"

    # Armazena o chamado na lista
    chamados.append(chamado)

    # Incrementa o identificador para o proximo chamado
    proximo_id += 1

    return {
        "mensagem": "Chamado criado com sucesso",
        "chamado": chamado
    }, 201


@app.get("/chamados")
def listar_chamados():
    """Retorna todos os chamados cadastrados"""
    return chamados, 200


@app.get("/chamados/<int:chamado_id>")
def consultar_chamado(chamado_id):
    """Consulta um chamado pelo identificador"""

    for chamado in chamados:
        if chamado["id"] == chamado_id:
            return chamado, 200

    return {
        "mensagem": "Chamado não encontrado"
    }, 404
