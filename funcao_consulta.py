import os
import pandas as pd
from classe_Pessoa import Pessoa
from conexao_SQL import conexao_sql
from colorama import Fore, Style, init
init(autoreset=True)
from tabulate import tabulate
import time
import sys
from funcao_inserir_dados import Inserir_Dados

def Consulta():
    while True:
        conexao = conexao_sql()
        cursor = conexao.cursor()
        os.system('cls' if os.name == 'nt' else 'clear')

        print(f"{Fore.MAGENTA}{Style.BRIGHT}┌{'─' * 58}┐")
        print(f"{Fore.MAGENTA}{Style.BRIGHT}│{Fore.CYAN}{Style.BRIGHT} {' ' * 19}PAINEL DE CONSULTAS{' ' * 18}{Fore.MAGENTA}{Style.BRIGHT} │")
        print(f"{Fore.MAGENTA}{Style.BRIGHT}└{'─' * 58}┘\n")
    
        print(f"{Fore.YELLOW}1 ->{Fore.WHITE} Consultar Tabela Completa")
        print(f"{Fore.YELLOW}2 ->{Fore.WHITE} Consultar Por Nome")
        print(f"{Fore.YELLOW}3 ->{Fore.WHITE} Consultar Valor Total Gasto Por Usuário")
    
        for letra in "Digite a opção desejada: ":
            sys.stdout.write(f"{Fore.CYAN}{letra}{Fore.WHITE}")
            sys.stdout.flush()
            time.sleep(0.05)
        escolha = input().strip()

        if escolha == '1':
            cursor.execute("SELECT Nome, Valor, Descricao, Data_Compra, Qtd_Parcelas, Parcelas_Paga FROM Tb_Cartao")
            res = cursor.fetchall()
            cols = [desc[0] for desc in cursor.description]
            df = pd.DataFrame.from_records(res, columns=cols)
        
        elif escolha == '2':
            for letra in "❓Digite o nome para consulta: ":
                sys.stdout.write(f"{Fore.YELLOW}{letra}{Fore.WHITE}")
                sys.stdout.flush()
                time.sleep(0.05)
            nome = input().strip()
            cursor.execute("SELECT Nome, Valor, Descricao, Data_Compra, Qtd_Parcelas,Parcelas_Paga FROM Tb_Cartao WHERE Nome LIKE ?", (f'%{nome}%',))
            res = cursor.fetchall()
            cols = [desc[0] for desc in cursor.description]
            df = pd.DataFrame.from_records(res, columns=cols)
            gasto_total = df['Valor'].sum()
            pessoa = Pessoa(nome,gasto_total)
            print(pessoa.falar())

        elif escolha == '3':
            cursor.execute("SELECT Nome, SUM(Valor) AS Total_Gasto FROM Tb_Cartao GROUP BY Nome")
            res = cursor.fetchall()
            cols = [desc[0] for desc in cursor.description]
            df = pd.DataFrame.from_records(res, columns=cols)
        try:            
            if not df.empty:
                if 'Valor' in df.columns:
                    df['Valor'] = df['Valor'].apply(lambda x: f"R$ {float(x):,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))
                if 'Total_Gasto' in df.columns:
                    df['Total_Gasto'] = df['Total_Gasto'].apply(lambda x: f"R$ {float(x):,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))
                print("\n" + Fore.GREEN + Style.BRIGHT + "📊 RESULTADOS ENCONTRADOS:" + Fore.WHITE)
                print(tabulate(df, headers='keys', tablefmt='fancy_grid', showindex=False))
                for letra in '❓ Deseja voltar ao menu? (S/N):':
                    sys.stdout.write(f"{Fore.YELLOW}{letra}{Fore.WHITE}")
                    sys.stdout.flush()
                    time.sleep(0.05)
                voltar = input().strip().upper()

                if voltar == 'S':
                    continue
                else:
                    time.sleep(1)
                    print(f'\n{Fore.GREEN}✔ PROGRAMA ENCERRADO. Até a próxima!')
                    break
            else:
                print(f'\n{Fore.RED}ℹ Nenhum dado encontrado.')

        except Exception as e:
            print(f"\n{Fore.RED}❌ Erro na consulta: {e}")
    
        finally:
            cursor.close()
            conexao.close()
            print("Banco de dados desconectado.")

Consulta()