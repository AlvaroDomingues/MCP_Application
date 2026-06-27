```md
# MCP Estoque Demo

Aplicação simples e didática em **Python** para demonstrar o funcionamento do **Model Context Protocol (MCP)**.

O projeto simula um assistente de IA que precisa consultar o estoque de uma loja. Em vez de acessar diretamente o banco de dados ou implementar integrações específicas, o assistente utiliza um **servidor MCP**, que expõe uma ferramenta de consulta de estoque de forma padronizada.

O objetivo é demonstrar como o MCP permite que modelos de IA descubram e utilizem ferramentas externas através de um protocolo comum.

---

# Contexto do problema

Imagine uma empresa que deseja adicionar um assistente de IA ao seu sistema de estoque. Esse assistente precisa responder perguntas como:

- Quantas unidades de Notebook existem?
- O produto Mouse está disponível?
- Qual a quantidade de Monitores em estoque?

Uma abordagem tradicional faria com que o modelo de IA acessasse diretamente o banco de dados ou utilizasse uma API criada especificamente para ele.

Essa solução apresenta alguns problemas:

- forte acoplamento entre a IA e o sistema;
- necessidade de desenvolver integrações específicas para diferentes modelos de IA;
- maior custo de manutenção;
- dificuldade para reutilizar a mesma integração em outros clientes ou aplicações.

---

# Solução proposta

Neste projeto, o problema é resolvido utilizando o **Model Context Protocol (MCP)**.

O sistema de estoque disponibiliza uma ferramenta chamada **consultar_estoque** através de um servidor MCP.

O cliente MCP (representando o assistente de IA):

1. inicia uma sessão com o servidor;
2. descobre automaticamente quais ferramentas estão disponíveis;
3. chama a ferramenta `consultar_estoque`;
4. recebe uma resposta estruturada;
5. apresenta o resultado ao usuário.

Dessa forma, o modelo de IA não precisa conhecer como o sistema interno funciona. Ele apenas utiliza as ferramentas disponibilizadas pelo protocolo.

---

# Por que utilizar o MCP?

O **Model Context Protocol (MCP)** foi criado para padronizar a comunicação entre modelos de IA e ferramentas externas.

Enquanto protocolos como HTTP e TCP são responsáveis pelo transporte e comunicação entre aplicações, o MCP atua em um nível mais alto, definindo uma forma padronizada para que modelos de IA descubram, invoquem e utilizem recursos disponibilizados por outros sistemas.

Neste cenário, o MCP foi escolhido porque resolve exatamente o problema da interoperabilidade entre um assistente de IA e um sistema de estoque.

---

# Por que o MCP é a melhor solução para este problema?

O MCP oferece diversas vantagens em relação a integrações tradicionais:

- **Padronização:** define uma interface comum para disponibilizar ferramentas aos modelos de IA.
- **Baixo acoplamento:** o cliente não precisa conhecer detalhes da implementação do sistema.
- **Reutilização:** o mesmo servidor MCP pode ser utilizado por diferentes modelos de IA ou clientes.
- **Escalabilidade:** novas ferramentas podem ser adicionadas ao servidor sem alterar o cliente.
- **Descoberta automática:** o cliente pode listar dinamicamente as ferramentas disponíveis antes de utilizá-las.
- **Facilidade de manutenção:** alterações internas do sistema não exigem mudanças na forma como o cliente consome a ferramenta.

Essas características tornam o MCP especialmente adequado para aplicações que integram modelos de IA com sistemas corporativos, bancos de dados, APIs e outras fontes de informação.

---

# Estrutura do projeto

```

mcp-estoque-demo/
├── server.py
├── client.py
├── requirements.txt
└── README.md

```

---

# Como funciona

O fluxo de comunicação ocorre da seguinte forma:

1. O cliente inicia o servidor MCP utilizando o transporte **stdio**.
2. O servidor registra e disponibiliza a ferramenta `consultar_estoque`.
3. O cliente estabelece uma sessão MCP.
4. O cliente solicita a lista de ferramentas disponíveis.
5. O cliente invoca a ferramenta `consultar_estoque`.
6. O servidor consulta um banco de dados simulado (dicionário em memória).
7. O servidor retorna uma resposta estruturada.
8. O cliente interpreta a resposta e apresenta o resultado ao usuário.

Fluxo simplificado:

```

Usuário
│
▼
Cliente MCP
│
▼
Servidor MCP
│
▼
consultar_estoque()
│
▼
Banco de dados em memória

```

---

# Componentes

## `server.py`

Cria um servidor MCP utilizando **FastMCP**.

O servidor disponibiliza a ferramenta:

```

consultar_estoque(produto)

````

Essa ferramenta recebe o nome de um produto e retorna sua quantidade em estoque.

---

## `client.py`

Representa o assistente de IA.

O cliente:

- inicia o servidor MCP;
- abre uma sessão MCP;
- descobre as ferramentas disponíveis;
- chama `consultar_estoque`;
- recebe uma resposta estruturada;
- exibe a informação ao usuário.

---

# Requisitos

- Python 3.10 ou superior
- SDK oficial do MCP para Python

---

# Instalação

Crie e ative um ambiente virtual:

```bash
python -m venv .venv
````

### Windows (PowerShell)

```bash
.\.venv\Scripts\Activate.ps1
```

### Linux/macOS

```bash
source .venv/bin/activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

---

# Execução

Consultar o produto padrão:

```bash
python client.py
```

Consultar outro produto:

```bash
python client.py mouse
```

---

# Exemplo de saída

```text
Ferramentas expostas pelo servidor MCP:
- consultar_estoque

Usuário:
Temos "mouse" em estoque?

Assistente:
Vou consultar o servidor MCP da loja...

Resposta estruturada recebida do MCP:

{
  "produto": "mouse",
  "encontrado": true,
  "quantidade": 25,
  "mensagem": "Temos 25 unidade(s) de 'mouse' em estoque."
}

Assistente:
Temos 25 unidade(s) de "mouse" em estoque.
```

---

# Produtos disponíveis

* notebook
* mouse
* teclado
* monitor
* cadeira

---

# Observações

Este projeto foi desenvolvido com fins exclusivamente didáticos.

Não foram utilizados banco de dados real, autenticação, interface gráfica, servidor web ou persistência de dados, pois o objetivo é demonstrar apenas o fluxo mínimo de comunicação entre um **cliente MCP** e um **servidor MCP**.

Apesar da simplicidade do exemplo, a arquitetura apresentada é semelhante à utilizada em aplicações reais, nas quais modelos de IA interagem com sistemas externos através do **Model Context Protocol**, promovendo padronização, desacoplamento e reutilização das integrações.

```
```
