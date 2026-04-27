import pyodbc as sql

def conexao_sql():
    conexao = sql.connect(
        'DRIVER={SQL Server};'
        'SERVER=JACKSON;'
        'DATABASE=Cartao_Licerio;'
        'Trusted_Connection=yes;'
    )
    return conexao