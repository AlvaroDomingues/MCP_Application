from typing import TypedDict

from mcp.server.fastmcp import FastMCP


class EstoqueResultado(TypedDict):
    produto: str
    encontrado: bool
    quantidade: int
    mensagem: str


mcp = FastMCP("Loja Estoque Demo", log_level="ERROR")

# Estoque ficticio em memoria. Nao ha banco de dados nem persistencia nesta demo.
ESTOQUE = {
    "notebook": 8,
    "mouse": 25,
    "teclado": 14,
    "monitor": 6,
    "cadeira": 3,
}


@mcp.tool()
def consultar_estoque(produto: str) -> EstoqueResultado:
    """Consulta a quantidade disponivel de um produto no estoque da loja."""
    produto_normalizado = produto.strip().lower()

    if not produto_normalizado:
        return {
            "produto": produto,
            "encontrado": False,
            "quantidade": 0,
            "mensagem": "Informe o nome de um produto para consultar o estoque.",
        }

    quantidade = ESTOQUE.get(produto_normalizado)

    if quantidade is None:
        return {
            "produto": produto_normalizado,
            "encontrado": False,
            "quantidade": 0,
            "mensagem": f"Produto '{produto_normalizado}' nao encontrado no estoque.",
        }

    return {
        "produto": produto_normalizado,
        "encontrado": True,
        "quantidade": quantidade,
        "mensagem": f"Temos {quantidade} unidade(s) de '{produto_normalizado}' em estoque.",
    }


if __name__ == "__main__":
    # O transporte stdio permite que um cliente MCP converse com este servidor
    # usando a entrada e saida padrao do processo.
    mcp.run()
