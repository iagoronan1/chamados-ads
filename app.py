
from flask import Flask, request, jsonify
from flasgger import Swagger

app = Flask(__name__)

swagger = Swagger(app, template={
    "swagger": "2.0",
    "info": {
        "title": "API de Chamados",
        "description": "API para gerenciamento de chamados de suporte",
        "version": "1.0.0"
    }
})

chamados = []
proximo_id = 1


@app.route("/", methods=["GET"])
def inicio():
    """
    Rota inicial da API.
    ---
    tags:
      - Inicial
    responses:
      200:
        description: API em funcionamento
    """
    return jsonify({"mensagem": "API de chamados em funcionamento"}), 200


@app.route("/chamados", methods=["POST"])
def criar_chamado():
    """
    Cadastra um novo chamado.
    ---
    tags:
      - Chamados
    parameters:
      - in: body
        name: chamado
        required: true
        schema:
          type: object
          required:
            - titulo
            - descricao
            - solicitante
            - prioridade
          properties:
            titulo:
              type: string
              example: Problema no computador
            descricao:
              type: string
              example: Computador não liga
            solicitante:
              type: string
              example: João
            prioridade:
              type: string
              example: alta
    responses:
      201:
        description: Chamado cadastrado com sucesso
      400:
        description: Dados inválidos
    """
    global proximo_id

    dados = request.get_json()

    chamado = {
        "id": proximo_id,
        "titulo": dados["titulo"],
        "descricao": dados["descricao"],
        "solicitante": dados["solicitante"],
        "prioridade": dados["prioridade"],
        "status": "aberto"
    }

    chamados.append(chamado)
    proximo_id += 1

    return jsonify({
        "mensagem": "Chamado cadastrado com sucesso",
        "chamado": chamado
    }), 201


@app.route("/chamados", methods=["GET"])
def listar_chamados():
    """
    Lista todos os chamados cadastrados.
    ---
    tags:
      - Chamados
    responses:
      200:
        description: Lista de chamados
        schema:
          type: array
          items:
            type: object
    """
    return jsonify(chamados), 200


@app.route("/chamados/<int:id>", methods=["GET"])
def consultar_chamado(id):
    """
    Consulta um chamado pelo ID.
    ---
    tags:
      - Chamados
    parameters:
      - name: id
        in: path
        type: integer
        required: true
        description: ID do chamado
    responses:
      200:
        description: Chamado encontrado
      404:
        description: Chamado não encontrado
    """
    for chamado in chamados:
        if chamado["id"] == id:
            return jsonify(chamado), 200

    return jsonify({"mensagem": "Chamado não encontrado"}), 404


@app.route("/chamados/<int:id>", methods=["PUT"])
def atualizar_chamado(id):
    """
    Atualiza os dados de um chamado existente.
    ---
    tags:
      - Chamados
    parameters:
      - name: id
        in: path
        type: integer
        required: true
        description: ID do chamado
      - in: body
        name: chamado
        required: true
        schema:
          type: object
          required:
            - titulo
            - descricao
            - solicitante
            - status
            - prioridade
          properties:
            titulo:
              type: string
              example: Computador atualizado
            descricao:
              type: string
              example: Problema resolvido parcialmente
            solicitante:
              type: string
              example: João
            status:
              type: string
              example: em andamento
            prioridade:
              type: string
              example: média
    responses:
      200:
        description: Chamado atualizado com sucesso
      404:
        description: Chamado não encontrado
    """
    for chamado in chamados:
        if chamado["id"] == id:
            dados = request.get_json()

            chamado["titulo"] = dados["titulo"]
            chamado["descricao"] = dados["descricao"]
            chamado["solicitante"] = dados["solicitante"]
            chamado["status"] = dados["status"]
            chamado["prioridade"] = dados["prioridade"]

            return jsonify(chamado), 200

    return jsonify({"mensagem": "Chamado não encontrado"}), 404


@app.route("/chamados/<int:id>", methods=["DELETE"])
def excluir_chamado(id):
    """
    Exclui um chamado pelo ID.
    ---
    tags:
      - Chamados
    parameters:
      - name: id
        in: path
        type: integer
        required: true
        description: ID do chamado
    responses:
      204:
        description: Chamado excluído com sucesso
      404:
        description: Chamado não encontrado
    """
    for chamado in chamados:
        if chamado["id"] == id:
            chamados.remove(chamado)
            return "", 204

    return jsonify({"mensagem": "Chamado não encontrado"}), 404
