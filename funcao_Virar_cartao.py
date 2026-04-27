import os
from classe_Pessoa import Pessoa
from conexao_SQL import conexao_sql
from colorama import Fore, Style, init

init(autoreset=True)

def Virar_Cartao():
    conexao = conexao_sql()
    cursor = conexao.cursor()

    try:
        # 1. Atualiza: Soma +1 em todas as parcelas pagas de uma vez
        # No SQL, usamos "coluna = coluna + 1"
        query_update = "UPDATE Tb_Cartao SET Parcelas_Paga = Parcelas_Paga + 1"
        cursor.execute(query_update)

        # 2. Deleta: Remove todas as linhas onde a parcela paga atingiu ou passou o total
        query_delete = "DELETE FROM Tb_Cartao WHERE Parcelas_Paga > Qtd_Parcelas"
        cursor.execute(query_delete)

        # 3. Confirma as alterações no banco
        conexao.commit()

        print('\n' + Fore.GREEN + Style.BRIGHT + ' ✔ SUCESSO:' + Fore.WHITE + ' Cartão virado e contas quitadas removidas!')

    except Exception as e:
        conexao.rollback()
        print(f'\n{Fore.RED}❌ ERRO AO VIRAR CARTÃO: {e}')
    
    finally:
        cursor.close()
        conexao.close()