# Gerenciamento de Produtos com SQLite (ProdutoManager)

Este é um projeto simples em Python para gerenciamento de um banco de dados de produtos usando a biblioteca `sqlite3`. Ele permite criar uma tabela, adicionar produtos e listar todos os produtos.

## Funcionalidades

 Criação de Tabela: Inicializa a tabela 'produtosmake' (se ela não existir) com os campos `id`, `nome` e `preco`.
 Adicionar Produto: Insere um novo produto no banco de dados.
 Listar Produtos: Exibe todos os produtos cadastrados.
 Atualizar Produto: Permite modificar o nome e o preço de um produto existente.
 Deletar Produto: Remove um produto do banco de dados.

##Pré-requisitos

Para rodar este projeto, você precisa ter o Python instalado.

 [Python 3.x](https://www.python.org/downloads/)

##Instalação

Não há bibliotecas externas a serem instaladas, pois `sqlite3` já vem nativo com o Python.

1.  Clone o repositório (Se for um repositório Git. Se não for, apenas certifique-se de ter os arquivos `database.py` e `main.py` no mesmo diretório).
    ```bash
    # Se você tiver um repositório
    git clone [SEU_LINK_DO_REPOSITORIO]
    cd [NOME_DO_PROJETO]
    ```

## Como Usar

O projeto é dividido em dois arquivos:
1.  `database.py`: Contém as funções de conexão e manipulação do banco de dados (criar tabela, adicionar e listar produtos).
2.  `main.py`: É o arquivo principal que chama as funções para executar o programa.

Para rodar o programa, execute o arquivo principal no terminal dentro da pasta do projeto:

```bash
python main.py