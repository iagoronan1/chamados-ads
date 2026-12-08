# Relatório de Testes – Semana 03

## Objetivo

Registrar os testes manuais realizados na API de chamados, utilizando a interface Swagger UI, verificando as operações de cadastro, consulta, atualização e exclusão.

## Ambiente de testes

- Ferramenta: Swagger UI (Flasgger)
- API: Flask
- Armazenamento: Lista em memória
- Documentação: `/apidocs/`

## Casos de teste

### Teste 1 – Listar chamados sem registros

- **Operação:** GET `/chamados`
- **Resultado esperado:** HTTP 200 e lista vazia.
- **Resultado observado:** HTTP 200 e retorno `[]`.
- **Status:** PASSOU.

### Teste 2 – Cadastrar o primeiro chamado

- **Operação:** POST `/chamados`
- **JSON enviado:**

```json
{
  "titulo": "Problema no computador",
  "descricao": "Computador não liga",
  "solicitante": "João",
  "prioridade": "alta"
}
```

- **Resultado esperado:** HTTP 201 e cadastro do chamado com ID automático e status aberto.
- **Resultado observado:** HTTP 201. Chamado cadastrado com ID 1 e status aberto.
- **Status:** PASSOU.

### Teste 3 – Cadastrar o segundo chamado

- **Operação:** POST `/chamados`
- **JSON enviado:**

```json
{
  "titulo": "Erro no sistema de impressão",
  "descricao": "Impressora não está imprimindo documentos",
  "solicitante": "Maria",
  "prioridade": "media"
}
```

- **Resultado esperado:** HTTP 201 e cadastro de um segundo chamado com ID diferente.
- **Resultado observado:** HTTP 201. Chamado cadastrado com ID 2 e status aberto.
- **Status:** PASSOU.

### Teste 4 – Consultar chamado existente

- **Operação:** GET `/chamados/1`
- **Resultado esperado:** HTTP 200 e dados do chamado solicitado.
- **Resultado observado:** HTTP 200. Os dados do chamado de ID 1 foram retornados corretamente.
- **Status:** PASSOU.

### Teste 5 – Consultar chamado inexistente

- **Operação:** GET `/chamados/999`
- **Resultado esperado:** HTTP 404 e mensagem de chamado não encontrado.
- **Resultado observado:** HTTP 404 e retorno `{"mensagem": "Chamado não encontrado"}`.
- **Status:** PASSOU.

### Teste 6 – Atualizar chamado existente

- **Operação:** PUT `/chamados/1`
- **JSON enviado:**

```json
{
  "titulo": "Computador atualizado",
  "descricao": "Computador liga, mas está muito lento",
  "solicitante": "João",
  "status": "em andamento",
  "prioridade": "media"
}
```

- **Resultado esperado:** HTTP 200, atualização dos campos e preservação do ID.
- **Resultado observado:** HTTP 200. Os dados foram atualizados corretamente e o ID permaneceu 1.
- **Status:** PASSOU.

### Teste 7 – Atualizar chamado inexistente

- **Operação:** PUT `/chamados/999`
- **JSON enviado:**

```json
{
  "titulo": "Computador atualizado",
  "descricao": "Computador liga, mas está muito lento",
  "solicitante": "João",
  "status": "em andamento",
  "prioridade": "media"
}
```

- **Resultado esperado:** HTTP 404 e mensagem de chamado não encontrado.
- **Resultado observado:** HTTP 404 e retorno `{"mensagem": "Chamado não encontrado"}`.
- **Status:** PASSOU.

### Teste 8 – Excluir chamado existente

- **Operação:** DELETE `/chamados/2`
- **Resultado esperado:** HTTP 204, sem conteúdo no corpo da resposta.
- **Resultado observado:** HTTP 204, sem conteúdo no corpo da resposta.
- **Status:** PASSOU.

### Teste 9 – Excluir chamado inexistente

- **Operação:** DELETE `/chamados/999`
- **Resultado esperado:** HTTP 404 e mensagem de chamado não encontrado.
- **Resultado observado:** HTTP 404 e retorno `{"mensagem": "Chamado não encontrado"}`.
- **Status:** PASSOU.

### Teste 10 – Verificar lista após exclusão

- **Operação:** GET `/chamados`
- **Resultado esperado:** HTTP 200 e retorno somente dos chamados restantes.
- **Resultado observado:** HTTP 200. Apenas o chamado de ID 1 foi retornado, com os dados atualizados. O chamado de ID 2 não apareceu na lista.
- **Status:** PASSOU.

## Conclusão

Foram realizados 10 testes manuais na API de chamados, utilizando o Swagger UI. Todas as operações apresentaram os resultados esperados, incluindo os cenários de sucesso e de erro para registros inexistentes.

**Resultado final: 10 testes aprovados.**cat README.md