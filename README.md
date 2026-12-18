# API de Chamados – Projeto chamados-ads

**Aluno:** Iago Ronan Almino Oliveira  
**Matrícula:** 2025012453

## Objetivo

Desenvolver uma API de chamados de suporte utilizando Python e Flask, como parte das atividades acadêmicas das Semanas 01, 02, 03 e 04.

O projeto permite cadastrar, consultar, atualizar e excluir chamados, utilizando banco de dados SQLite para armazenar os registros de forma persistente.

## Tecnologias utilizadas

- Python
- Flask
- Flasgger
- SQLite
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

## Inicialização do banco de dados

Antes de iniciar a API, execute o comando:

```bash
uv run python init_db.py
```

Esse comando cria o banco de dados SQLite e a tabela de chamados, caso ainda não existam.

O banco é armazenado em:

```text
instance/chamados.db
```

A inicialização não apaga os registros já cadastrados.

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

### Exemplo de cadastro (POST)

```json
{
  "titulo": "Problema no computador",
  "descricao": "Computador não está ligando corretamente",
  "solicitante": "João",
  "prioridade": "alta"
}
```

### Exemplo de atualização (PUT)

```json
{
  "titulo": "Computador atualizado",
  "descricao": "Computador voltou a funcionar, mas apresenta lentidão",
  "solicitante": "João",
  "prioridade": "média",
  "status": "em andamento"
}
```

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

Os chamados são armazenados em um banco de dados SQLite, localizado em `instance/chamados.db`.

Diferentemente das versões anteriores, os registros permanecem salvos mesmo após reiniciar a aplicação.

O arquivo `instance/` está incluído no `.gitignore` para evitar o envio do banco de dados local ao repositório.

## Testes

Foram realizados 15 testes manuais utilizando o Swagger UI, verificando:

- Cadastro de chamados;
- Listagem de chamados;
- Consulta por ID;
- Atualização de chamados;
- Exclusão de chamados;
- Tratamento de registros inexistentes;
- Persistência dos dados após reinicialização da API;
- Preservação dos registros ao inicializar novamente o banco.

Todos os 15 testes apresentaram os resultados esperados.

Os resultados estão registrados no arquivo `TESTES.md`.

## Atividades desenvolvidas

- **Semana 01:** Estrutura inicial da API com Flask.
- **Semana 02:** Implementação do cadastro e consulta de chamados.
- **Semana 03:** Implementação das operações de atualização e exclusão, documentação Swagger e testes manuais.
- **Semana 04:** Implementação do banco de dados SQLite, persistência dos registros e testes das operações CRUD.
