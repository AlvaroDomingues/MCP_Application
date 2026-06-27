# MCP Estoque Demo

Aplicação simples e didática em Python para demonstrar o uso do Model Context Protocol (MCP).

O projeto mostra um cliente MCP iniciando um servidor MCP local, descobrindo as ferramentas disponíveis e chamando uma ferramenta de consulta de estoque.

## Estrutura

```text
mcp-estoque-demo/
├── server.py
├── client.py
├── requirements.txt
└── README.md
```

## Como funciona

1. `server.py` cria um servidor MCP com `FastMCP`.
2. O servidor expõe a ferramenta `consultar_estoque`.
3. `client.py` inicia o servidor como subprocesso usando transporte `stdio`.
4. O cliente abre uma sessão MCP com `ClientSession`.
5. O cliente lista as ferramentas disponíveis.
6. O cliente chama `consultar_estoque` e imprime a resposta estruturada.

## Requisitos

- Python 3.10 ou superior.
- SDK oficial do MCP para Python.

## Instalação

Crie e ative um ambiente virtual:

```bash
python -m venv .venv
```

No Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

No macOS ou Linux:

```bash
source .venv/bin/activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

## Execução

Consulte o produto padrão (`notebook`):

```bash
python client.py
```

Consulte outro produto:

```bash
python client.py mouse
```

Exemplo de saída:

```text
Ferramentas expostas pelo servidor MCP: consultar_estoque
Usuario: temos 'mouse' em estoque?
Assistente: vou consultar o servidor MCP da loja...
Resposta estruturada recebida do MCP:
{
  "produto": "mouse",
  "encontrado": true,
  "quantidade": 25,
  "mensagem": "Temos 25 unidade(s) de 'mouse' em estoque."
}
Assistente: Temos 25 unidade(s) de 'mouse' em estoque.
```

## Produtos disponíveis

- `notebook`
- `mouse`
- `teclado`
- `monitor`
- `cadeira`

## Observações

Esta aplicação é intencionalmente pequena. Ela não usa banco de dados, autenticação, interface gráfica, servidor web ou persistência, porque o objetivo é demonstrar o fluxo mínimo de comunicação entre cliente MCP e servidor MCP.
