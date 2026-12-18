
import sqlite3
from pathlib import Path
from contextlib import closing

from flask import Flask, request, jsonify
from flasgger import Swagger

app = Flask(__name__)

# Caminho do banco de dados
BASE_DIR = Path(__file__).resolve().parent
DATABASE = BASE_DIR / "instance" / "chamados.db"


def conectar_banco():
    conexao = sqlite3.connect(DATABASE)
    conexao.row_factory = sqlite3.Row
    return conexao


def validar_dados(dados, campos):
    if not isinstance(dados, dict):
        return "Envie os dados em formato JSON."

    for campo in campos:
        if campo not in dados:
            return f"O campo '{campo}' é obrigatório."

        if not isinstance(dados[campo], str) or not dados[campo].strip():
            return f"O campo '{campo}' deve ser um texto não vazio."

    return None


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
    return jsonify({
        "mensagem": "API de chamados em funcionamento"
    }), 200


@app.route("/chamados", methods=["POST"])
def criar_chamado():
    """
    Cadastra um novo chamado no SQLite.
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
    dados = request.get_json(silent=True)

    erro = validar_dados(
        dados,
        ["titulo", "descricao", "solicitante", "prioridade"]
    )

    if erro:
        return jsonify({"mensagem": erro}), 400

    with closing(conectar_banco()) as conexao:
        with conexao:
            cursor = conexao.execute(
                """
                INSERT INTO chamados
                    (titulo, descricao, solicitante, prioridade, status)
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    dados["titulo"],
                    dados["descricao"],
                    dados["solicitante"],
                    dados["prioridade"],
                    "aberto"
                )
            )

            chamado_id = cursor.lastrowid

            chamado = conexao.execute(
                "SELECT * FROM chamados WHERE id = ?",
                (chamado_id,)
            ).fetchone()

    return jsonify({
        "mensagem": "Chamado cadastrado com sucesso",
        "chamado": dict(chamado)
    }), 201


@app.route("/chamados", methods=["GET"])
def listar_chamados():
    """
    Lista todos os chamados cadastrados no SQLite.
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
            properties:
              id:
                type: integer
              titulo:
                type: string
              descricao:
                type: string
              solicitante:
                type: string
              prioridade:
                type: string
              status:
                type: string
    """
    with closing(conectar_banco()) as conexao:
        chamados = conexao.execute(
            "SELECT * FROM chamados ORDER BY id"
        ).fetchall()

    return jsonify([dict(chamado) for chamado in chamados]), 200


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
    with closing(conectar_banco()) as conexao:
        chamado = conexao.execute(
            "SELECT * FROM chamados WHERE id = ?",
            (id,)
        ).fetchone()

    if chamado is None:
        return jsonify({
            "mensagem": "Chamado não encontrado"
        }), 404

    return jsonify(dict(chamado)), 200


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
            - prioridade
            - status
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
            prioridade:
              type: string
              example: média
            status:
              type: string
              example: em andamento
    responses:
      200:
        description: Chamado atualizado com sucesso
      400:
        description: Dados inválidos
      404:
        description: Chamado não encontrado
    """
    dados = request.get_json(silent=True)

    erro = validar_dados(
        dados,
        ["titulo", "descricao", "solicitante", "prioridade", "status"]
    )

    if erro:
        return jsonify({"mensagem": erro}), 400

    with closing(conectar_banco()) as conexao:
        with conexao:
            cursor = conexao.execute(
                """
                UPDATE chamados
                SET titulo = ?,
                    descricao = ?,
                    solicitante = ?,
                    prioridade = ?,
                    status = ?
                WHERE id = ?
                """,
                (
                    dados["titulo"],
                    dados["descricao"],
                    dados["solicitante"],
                    dados["prioridade"],
                    dados["status"],
                    id
                )
            )

            if cursor.rowcount == 0:
                return jsonify({
                    "mensagem": "Chamado não encontrado"
                }), 404

            chamado = conexao.execute(
                "SELECT * FROM chamados WHERE id = ?",
                (id,)
            ).fetchone()

    return jsonify(dict(chamado)), 200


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
    with closing(conectar_banco()) as conexao:
        with conexao:
            cursor = conexao.execute(
                "DELETE FROM chamados WHERE id = ?",
                (id,)
            )

            if cursor.rowcount == 0:
                return jsonify({
                    "mensagem": "Chamado não encontrado"
                }), 404

    return "", 204


swagger = Swagger(app, template={
    "swagger": "2.0",
    "info": {
        "title": "API de Chamados",
        "description": "API para gerenciamento de chamados de suporte",
        "version": "1.0.0"
    }
})
