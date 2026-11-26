import mysql.connector
import pandas as pandas

# Construir a conexão com o servidor MYSQL
def conectar():
    conexao = mysql.connector.connect(
        host = "localhost", # onde esta o mysql
        user = "app_hortifruti",
        password = "App@Horti2026",
        database = "hortifruti" # o banco que vamos usar
    )
    return conexao 

def cadastrar(nome, categoria, preco):
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute(
        "INSERT INTO produto (nome, categoria, preco) VALUES (%s, %s, %s)",
        (nome, categoria, preco)
    )
    conexao.commit()
    cursor.close()
    conexao.close()