import pyodbc as sql
import pandas as pd
import os
from classe_Pessoa import Pessoa
from conexao_SQL import conexao_sql

conexao = conexao_sql()
cursor = conexao.cursor()

def tabela_cartao():


    cursor.execute('''
        IF NOT EXISTS (SELECT * FROM sys.tables WHERE name='Tb_Cartao')
        CREATE TABLE Tb_Cartao(
            ID_Cartao int identity(1,1) primary key,
            ID_Usuario int
                references Tb_Usuario(ID_Usuario),
            Nome varchar(100) not null,
            Valor smallmoney not null,
            Descricao varchar(255) not null,
            Data_Compra datetime not null,
            Qtd_Parcelas int null,
            Parcelas_Paga int null
        )
        ''')
    
if __name__ == '__main__':
    try:
        tabela_cartao()
        conexao.commit()
        print(f'Tabela criada com sucesso!')
    except Exception as e:
        conexao.rollback()
        print(f'Erro ao criar tabela: {e}')
    finally:
        conexao.close()
        print('Conexão com o banco de dados fechada.')

