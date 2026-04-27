import pyodbc as sql
import pandas as pd
import os
from classe_Pessoa import Pessoa
from conexao_SQL import conexao_sql

dados_usuario = []
dados_usuario = [
    '''inserir os usuarios do cartao aqui, exemplo: ('João'), ('Maria'), ('Carlos')''',
]

conexao = conexao_sql()
cursor = conexao.cursor()

def tabela_usuario():


    cursor.execute('''
        IF NOT EXISTS (SELECT * FROM sys.tables WHERE name='Tb_Usuario')
        CREATE TABLE Tb_Usuario(
            ID_Usuario int identity(1,1) primary key,
            Nome varchar(100) not null
        )
        ''')
    
    query = 'INSERT INTO Tb_Usuario (Nome) VALUES (?)'
    cursor.executemany(query, dados_usuario)

if __name__ == '__main__':
    try:
        tabela_usuario()
        conexao.commit()
        print(f'Tabela criada e {len(dados_usuario)} dados inseridos com sucesso!')
    except Exception as e:
        conexao.rollback()
        print(f'Erro ao criar tabela ou inserir dados: {e}')
    finally:
        conexao.close()
        print('Conexão com o banco de dados fechada.')
