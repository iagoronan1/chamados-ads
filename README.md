# chamados-ads

**Estudante:** IAGO RONAN ALMINO OLIVEIRA  
**Matrícula:** 2025012453

## Objetivo

Evoluir a API de chamados de suporte utilizando Python e Flask, como parte da atividade da Semana 02.

Nesta etapa, foram implementadas as funcionalidades de cadastro, listagem e consulta de chamados por identificador. Os dados são armazenados temporariamente em memória, utilizando estruturas Python, sem a necessidade de banco de dados.

## Tecnologias utilizadas

- Python
- Flask
- uv

## Instalação das dependências

Com o projeto clonado e o uv instalado, execute:

```bash
uv sync --locked
```

## Como executar a aplicação

Execute o seguinte comando no terminal:

```bash
uv run flask --app app run --host=0.0.0.0 --port=5000
```

## Acesso à API

Com a aplicação em execução, acesse:

[http://localhost:5000/](http://localhost:5000/)

## Endpoints implementados

| Método | Rota | Descrição |
|---|---|---|
| GET | `/` | Retorna mensagem de funcionamento da API |
| POST | `/chamados` | Cadastra um novo chamado |
| GET | `/chamados` | Retorna todos os chamados cadastrados |
| GET | `/chamados/{id}` | Consulta um chamado pelo identificador |

## Exemplo de cadastro

Para cadastrar um chamado, envie uma requisição `POST` para `/chamados`, com o seguinte objeto JSON:

```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```

A API gera automaticamente um identificador inteiro e define o status inicial como `aberto`.

### Resposta esperada

Status HTTP: `201 Created`

```json
{
  "mensagem": "Chamado criado com sucesso",
  "chamado": {
    "titulo": "Impressora sem conexão",
    "descricao": "A impressora do laboratório não aparece na rede.",
    "solicitante": "Ana",
    "prioridade": "media",
    "id": 1,
    "status": "aberto"
  }
}
```

## Consulta de chamados

A listagem dos chamados é realizada por meio de `GET /chamados`, retornando um array JSON com os registros cadastrados.

Para consultar um chamado específico, utilize `GET /chamados/{id}`, substituindo `{id}` pelo identificador desejado.

Caso o chamado não seja encontrado, a API retorna o status HTTP `404 Not Found` e a mensagem:

```json
{
  "mensagem": "Chamado não encontrado"
}
```

## Armazenamento dos dados

Os chamados são armazenados temporariamente em memória, utilizando uma lista Python.

Os dados podem ser perdidos ao reiniciar a aplicação, conforme previsto nos requisitos da atividade.

## Observação

Esta versão contempla as funcionalidades solicitadas para a atividade da Semana 02. Não foram implementadas funcionalidades de atualização, exclusão ou filtros de chamados.
