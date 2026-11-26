# Hortifruti - Cadastro de Produtos

Aplicação web simples para cadastrar produtos de um hortifruti (nome, categoria e preço), feita com **Python**, **Streamlit** e **MySQL**.

## Funcionalidades

- Formulário de cadastro de produto
- Categorias disponíveis: Fruta, Verdura e Legume
- Preço com ajuste de R$ 0,50 em R$ 0,50
- Os dados são salvos na tabela `produto` do MySQL

## Tecnologias

- Python 3
- [Streamlit](https://streamlit.io/) (interface web)
- MySQL (banco de dados)
- mysql-connector-python (conexão Python com o MySQL)
- pandas (importado em `banco.py`)

## Estrutura do projeto

```
hortifruti/
├── app.py                # Interface do Streamlit (formulário)
├── banco.py              # Conexão e funções do banco de dados
├── banco_hortifruti.sql  # Script de criação do banco, tabela e usuário
└── README.md
```

## Como executar

### 1. Pré-requisitos

- Python 3 instalado
- MySQL Server instalado e em execução

### 2. Criar o banco de dados

Abra o MySQL (Workbench ou terminal) e execute o conteúdo do arquivo `banco_hortifruti.sql`. Ele cria:

- o banco `hortifruti`
- a tabela `produto` (`id`, `nome`, `categoria`, `preco`)
- o usuário `app_hortifruti`, com permissão apenas de `SELECT` e `INSERT` na tabela `produto`

### 3. Instalar as dependências

```
pip install streamlit mysql-connector-python pandas
```

### 4. Rodar a aplicação

Entre na pasta do projeto (onde está o `app.py`) e execute:

```
streamlit run app.py
```

O navegador abrirá automaticamente em `http://localhost:8501`.

## Configuração

A conexão com o banco está na função `conectar()` do arquivo `banco.py`. Se o seu MySQL usar outro host, usuário, senha ou nome de banco, altere os valores ali.

## Problemas comuns

- **`File does not exist: app.py`**: o terminal não está na pasta do projeto. Use `cd` para entrar na pasta antes de rodar o comando.
- **Erro de acesso negado ao MySQL**: confira se o script `.sql` foi executado e se usuário e senha em `banco.py` são os mesmos do script.

## Estrutura da tabela `produto`

| Campo     | Tipo          | Observação              |
|-----------|---------------|-------------------------|
| id        | INT           | Chave primária, automático |
| nome      | VARCHAR(50)   | Obrigatório             |
| categoria | VARCHAR(20)   | Obrigatório             |
| preco     | DECIMAL(7,2)  | Obrigatório             |
