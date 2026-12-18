# Relatório de Testes – Semana 04

## Objetivo

Registrar os testes manuais realizados na API de chamados, verificando as operações CRUD com armazenamento em banco de dados SQLite e a persistência dos registros.

## Ambiente de testes

- Ferramenta: Swagger UI (Flasgger)
- API: Flask
- Banco de dados: SQLite
- Documentação: `/apidocs/`

## Casos de teste

### Teste 1 – Listar chamados sem registros
- **Operação:** GET `/chamados`
- **Resultado esperado:** HTTP 200 e lista vazia.
- **Resultado observado:** HTTP 200 e retorno `[]`.
- **Status:** PASSOU.

### Teste 2 – Cadastrar chamado
- **Operação:** POST `/chamados`
- **Resultado observado:** HTTP 201. Chamado cadastrado com ID 1 e status `aberto`.
- **Status:** PASSOU.

### Teste 3 – Consultar chamado existente
- **Operação:** GET `/chamados/1`
- **Resultado observado:** HTTP 200 e dados do chamado retornados corretamente.
- **Status:** PASSOU.

### Teste 4 – Atualizar chamado existente
- **Operação:** PUT `/chamados/1`
- **Resultado observado:** HTTP 200. Os campos foram atualizados e o ID permaneceu 1.
- **Status:** PASSOU.

### Teste 5 – Consultar chamado após atualização
- **Operação:** GET `/chamados/1`
- **Resultado observado:** HTTP 200. Os dados atualizados foram retornados.
- **Status:** PASSOU.

### Teste 6 – Verificar persistência após inicializar o banco
- **Operação:** Executar `uv run python init_db.py` e consultar o chamado.
- **Resultado observado:** O registro permaneceu salvo.
- **Status:** PASSOU.

### Teste 7 – Verificar persistência após reiniciar a API
- **Operação:** Reiniciar a API e executar GET `/chamados/1`.
- **Resultado observado:** HTTP 200. Os dados continuaram disponíveis.
- **Status:** PASSOU.

### Teste 8 – Cadastrar segundo chamado
- **Operação:** POST `/chamados`
- **Resultado observado:** HTTP 201. Segundo chamado cadastrado com ID 2 e status `aberto`.
- **Status:** PASSOU.

### Teste 9 – Listar chamados
- **Operação:** GET `/chamados`
- **Resultado observado:** HTTP 200. Os chamados de IDs 1 e 2 foram retornados.
- **Status:** PASSOU.

### Teste 10 – Excluir chamado existente
- **Operação:** DELETE `/chamados/1`
- **Resultado observado:** HTTP 204, sem conteúdo no corpo da resposta.
- **Status:** PASSOU.

### Teste 11 – Verificar exclusão sem afetar outros registros
- **Operação:** GET `/chamados`
- **Resultado observado:** HTTP 200. Somente o chamado de ID 2 permaneceu na lista.
- **Status:** PASSOU.

### Teste 12 – Consultar chamado inexistente
- **Operação:** GET `/chamados/999`
- **Resultado observado:** HTTP 404 e mensagem `Chamado não encontrado`.
- **Status:** PASSOU.

### Teste 13 – Atualizar chamado inexistente
- **Operação:** PUT `/chamados/999`
- **Resultado observado:** HTTP 404 e mensagem `Chamado não encontrado`.
- **Status:** PASSOU.

### Teste 14 – Excluir chamado inexistente
- **Operação:** DELETE `/chamados/999`
- **Resultado observado:** HTTP 404 e mensagem `Chamado não encontrado`.
- **Status:** PASSOU.

### Teste 15 – Verificar persistência após exclusão e reiniciar a API
- **Operação:** Reiniciar a API e executar GET `/chamados`.
- **Resultado observado:** HTTP 200. Somente o chamado de ID 2 permaneceu salvo.
- **Status:** PASSOU.

## Conclusão

Foram realizados 15 testes manuais na API de chamados. Todas as operações apresentaram os resultados esperados, incluindo cadastro, consulta, atualização, exclusão, tratamento de registros inexistentes e persistência dos dados no SQLite.

**Resultado final: 15 testes aprovados.**
