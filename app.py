from flask import Flask

app = Flask(__name__)

"""
ROTAS DA APLICAÇÃO
"""


@app.get("/")
def inicio():
    """Rota inicial da aplicação"""
    return {
        "mensagem": "API funcionando"
    }

@app.post("/chamados")
def create_chamado():
    pass

@app.get("/chamados")
def get_chamados():
    return []

@app.get("/chamados/<int:chamado_id>")
def get_chamados_by_id(chamado_id)
    """retorna o chamado que tem id == chamado_id"""
    return {
        "id": chamado_id, 
        "Titulo": "Impressora com problema",
        "Status": "Aberto",
    }

