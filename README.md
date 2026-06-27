# MCP Estoque Demo

Aplicação simples e didática em **Python** para demonstrar o funcionamento do
**Model Context Protocol (MCP)**.

O projeto simula um assistente de IA que precisa consultar o estoque de uma
loja. Em vez de acessar diretamente o banco de dados ou implementar integrações
específicas, o assistente utiliza um **servidor MCP**, que expõe uma ferramenta
de consulta de estoque de forma padronizada.

O objetivo é demonstrar como o MCP permite que modelos de IA descubram e
utilizem ferramentas externas por meio de um protocolo comum.

## Contexto do problema

Imagine uma empresa que deseja adicionar um assistente de IA ao seu sistema de
estoque. Esse assistente precisa responder perguntas como:

* Quantas unidades de Notebook existem?

* O produto Mouse está disponível?

* Qual a quantidade de Monitores em estoque?

Uma abordagem tradicional faria com que o modelo de IA acessasse diretamente o
banco de dados ou consumisse uma API criada especificamente para ele.

Embora essa abordagem funcione, ela apresenta alguns problemas:

* Forte acoplamento entre o modelo de IA e o sistema.

* Necessidade de criar integrações específicas para diferentes modelos de IA.

* Maior custo de manutenção.

* Baixa reutilização das integrações.

* Dificuldade para substituir o modelo de IA futuramente.

## Solução proposta

Neste projeto, o problema é resolvido utilizando o
**Model Context Protocol (MCP)**.

O sistema de estoque disponibiliza uma ferramenta chamada
`consultar_estoque` por meio de um servidor MCP.

O cliente MCP, representando o assistente de IA:

1. Inicia uma sessão com o servidor.
2. Descobre automaticamente quais ferramentas estão disponíveis.
3. Chama a ferramenta `consultar_estoque`.
4. Recebe uma resposta estruturada.
5. Apresenta o resultado ao usuário.

Dessa forma, o modelo de IA não precisa conhecer como o sistema foi
implementado. Ele apenas utiliza as ferramentas disponibilizadas pelo protocolo.

## Por que utilizar o MCP?

O **Model Context Protocol (MCP)** foi criado para padronizar a comunicação
entre modelos de IA e ferramentas externas.

Enquanto protocolos como **TCP** e **HTTP** são responsáveis pelo transporte e
comunicação entre aplicações, o MCP atua em uma camada superior, definindo uma
forma padronizada para que modelos de IA descubram, invoquem e utilizem
ferramentas disponibilizadas por outros sistemas.

Neste cenário, o MCP foi escolhido porque resolve exatamente o problema da
interoperabilidade entre um assistente de IA e um sistema de estoque.

## Por que o MCP é a melhor solução?

O MCP oferece diversas vantagens em relação às integrações tradicionais:

* **Padronização:** define uma interface única para disponibilizar ferramentas
  aos modelos de IA.

* **Baixo acoplamento:** o cliente não precisa conhecer detalhes internos da
  aplicação.

* **Reutilização:** o mesmo servidor MCP pode ser utilizado por diferentes
  modelos de IA.

* **Escalabilidade:** novas ferramentas podem ser adicionadas sem alterar o
  cliente.

* **Descoberta automática:** o cliente pode identificar dinamicamente quais
  ferramentas estão disponíveis.

* **Facilidade de manutenção:** mudanças internas no sistema não afetam a
  comunicação com o cliente.

Essas características tornam o MCP especialmente adequado para aplicações que
integram modelos de IA com bancos de dados, APIs, sistemas corporativos e outras
fontes de informação.

## Estrutura do projeto

* `client.py`: cliente MCP que inicia a sessão e chama a ferramenta.

* `server.py`: servidor MCP que expõe a ferramenta `consultar_estoque`.

* `requirements.txt`: dependência do SDK oficial do MCP para Python.

* `README.md`: documentação didática do projeto.

## Arquitetura da solução

Fluxo em alto nível:

1. **Usuário** faz uma pergunta sobre o estoque.
2. **Cliente MCP** representa o assistente de IA.
3. **Servidor MCP** expõe ferramentas disponíveis para o cliente.
4. **Ferramenta** **`consultar_estoque`** consulta o estoque em memória.
5. **Cliente MCP** apresenta a resposta ao usuário.

## Fluxo de funcionamento

1. Usuário faz uma pergunta.
2. Cliente MCP inicia uma sessão.
3. Cliente descobre as ferramentas disponíveis.
4. Cliente chama `consultar_estoque()`.
5. Servidor consulta o estoque.
6. Servidor retorna uma resposta estruturada.
7. Cliente apresenta o resultado ao usuário.

## Componentes

### `server.py`

Responsável por criar o servidor MCP utilizando **FastMCP**.

O servidor expõe a ferramenta `consultar_estoque(produto)`, que recebe o nome
de um produto e retorna sua quantidade disponível.

### `client.py`

Representa o assistente de IA.

O cliente é responsável por:

* iniciar o servidor MCP;

* abrir uma sessão MCP;

* listar as ferramentas disponíveis;

* chamar `consultar_estoque`;

* receber a resposta estruturada;

* apresentar o resultado ao usuário.

## Requisitos

* Python 3.10 ou superior

* SDK oficial do MCP para Python

## Instalação

Crie um ambiente virtual:

```bash
python -m venv .venv
```

No Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

No Linux/macOS:

```bash
source .venv/bin/activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

## Execução

Consultar o produto padrão:

```bash
python client.py
```

Consultar outro produto:

```bash
python client.py mouse
```

## Exemplo de saída

Ferramentas encontradas:

* `consultar_estoque`

Pergunta do usuário:

> Temos "mouse" em estoque?

Resposta estruturada recebida do servidor MCP:

```json
{
  "produto": "mouse",
  "encontrado": true,
  "quantidade": 25,
  "mensagem": "Temos 25 unidade(s) de mouse em estoque."
}
```

Resposta final do assistente:

> Temos 25 unidade(s) de "mouse" em estoque.

## Produtos disponíveis

* Notebook: 12 unidades

* Mouse: 25 unidades

* Teclado: 18 unidades

* Monitor: 7 unidades

* Cadeira: 15 unidades

## Conclusão

Este projeto foi desenvolvido com finalidade exclusivamente didática.

Ele demonstra, de forma simples, como um cliente MCP pode descobrir e utilizar
ferramentas disponibilizadas por um servidor MCP, sem conhecer detalhes internos
da implementação.

Embora utilize apenas um dicionário em memória como fonte de dados, a mesma
arquitetura pode ser aplicada em cenários reais, nos quais o servidor MCP acessa
bancos de dados, APIs, sistemas ERP, CRMs, serviços em nuvem ou qualquer outra
fonte de informação.

Esse desacoplamento entre o modelo de IA e os sistemas externos é justamente um
dos principais benefícios oferecidos pelo **Model Context Protocol**.
