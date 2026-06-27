import argparse
import asyncio
import json
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def consultar_produto(produto: str) -> None:
    server_path = Path(__file__).with_name("server.py")

    server_params = StdioServerParameters(
        command=sys.executable,
        args=[str(server_path)],
    )

    # O cliente inicia o servidor MCP local e conversa com ele via stdio.
    async with stdio_client(server_params) as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()

            tools = await session.list_tools()
            tool_names = [tool.name for tool in tools.tools]
            print(f"Ferramentas expostas pelo servidor MCP: {', '.join(tool_names)}")

            print(f"Usuario: temos '{produto}' em estoque?")
            print("Assistente: vou consultar o servidor MCP da loja...")

            result = await session.call_tool(
                "consultar_estoque",
                arguments={"produto": produto},
            )

            dados = result.structuredContent
            if dados is None:
                # Fallback didatico para facilitar a leitura caso a resposta venha
                # apenas como conteudo textual em alguma versao do SDK.
                print("Resposta bruta do MCP:")
                for content in result.content:
                    print(content)
                return

            print("Resposta estruturada recebida do MCP:")
            print(json.dumps(dados, ensure_ascii=False, indent=2))
            print(f"Assistente: {dados['mensagem']}")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Cliente MCP didatico que consulta o estoque de uma loja.",
    )
    parser.add_argument(
        "produto",
        nargs="?",
        default="notebook",
        help="Nome do produto a consultar. Exemplo: notebook, mouse, teclado.",
    )
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    asyncio.run(consultar_produto(args.produto))
