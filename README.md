# API de Chamados – Projeto chamados-ads

**Aluno:** Iago Ronan Almino Oliveira  
**Matrícula:** 2025012453

## Objetivo

Desenvolver uma API de chamados de suporte utilizando Python e Flask, como parte das atividades acadêmicas das Semanas 01, 02 e 03.

O projeto permite cadastrar, consultar, atualizar e excluir chamados, utilizando armazenamento em memória.

## Tecnologias utilizadas

- Python
- Flask
- Flasgger
- UV
- Swagger UI
- Git e GitHub

## Instalação

Clone o repositório:

```bash
git clone https://github.com/iagoronan1/chamados-ads.git
```

Entre na pasta do projeto:

```bash
cd chamados-ads
```

Instale as dependências:

```bash
uv sync
```

## Execução

Inicie a aplicação com o comando:

```bash
uv run flask --app app run --host=0.0.0.0 --port=5000
```

## Endpoints disponíveis

| Método | Endpoint | Descrição |
|---|---|---|
| GET | `/` | Verifica se a API está funcionando |
| POST | `/chamados` | Cadastra um chamado |
| GET | `/chamados` | Lista todos os chamados |
| GET | `/chamados/{id}` | Consulta um chamado pelo ID |
| PUT | `/chamados/{id}` | Atualiza um chamado pelo ID |
| DELETE | `/chamados/{id}` | Exclui um chamado pelo ID |

## Estrutura dos chamados

Para cadastrar um chamado, são informados os seguintes campos:

- `titulo`
- `descricao`
- `solicitante`
- `prioridade`

O sistema gera automaticamente um ID único e define o status inicial como `aberto`.

Na atualização, também é possível alterar o status do chamado.

## Documentação Swagger

A API possui documentação interativa utilizando Flasgger.

Para acessar, inicie a aplicação e abra:

```text
/apidocs/
```

A documentação permite visualizar e executar as operações disponíveis na API.

O arquivo da especificação Swagger pode ser acessado em:

```text
/apispec_1.json
```

## Armazenamento dos dados

Os chamados são armazenados temporariamente em memória, utilizando uma lista Python.

Os dados podem ser perdidos ao reiniciar a aplicação, pois não foi utilizado banco de dados nesta atividade.

## Testes

Foram realizados 10 testes manuais utilizando o Swagger UI, verificando:

- Cadastro de chamados;
- Listagem de chamados;
- Consulta por ID;
- Atualização de chamados;
- Exclusão de chamados;
- Tratamento de registros inexistentes.

Todos os 10 testes apresentaram os resultados esperados.

Os resultados estão registrados no arquivo `TESTES.md`.

## Atividades desenvolvidas

- **Semana 01:** Estrutura inicial da API com Flask.
- **Semana 02:** Implementação do cadastro e consulta de chamados.
- **Semana 03:** Implementação das operações de atualização e exclusão, documentação Swagger e testes manuais.