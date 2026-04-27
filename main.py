from funcao_inserir_dados import Inserir_Dados
from funcao_consulta import Consulta
from funcao_Virar_cartao import Virar_Cartao
from colorama import Fore, Style, init
init(autoreset=True)
import sys 
import time
import os

def main():
    margem = '            '
    while True:
        print(f"{Fore.MAGENTA}{Style.BRIGHT}┌{'─' * 58}┐")
        print(f"{Fore.MAGENTA}{Style.BRIGHT}│{Fore.CYAN}{Style.BRIGHT} {' ' * 19}CARTÃO{' ' * 22}{Fore.MAGENTA}{Style.BRIGHT}  │")
        print(f"{Fore.MAGENTA}{Style.BRIGHT}└{'─' * 58}┘\n")

        print(f"{Fore.YELLOW}{margem}1 ->{Fore.WHITE} Inserir Dados")
        print(f"{Fore.YELLOW}{margem}2 ->{Fore.WHITE} Consultar Dados")
        print(f"{Fore.YELLOW}{margem}3 ->{Fore.WHITE} Virar Cartão (Avançar Mês)")
        print(f"{Fore.YELLOW}{margem}4 ->{Fore.WHITE} Sair do Programa\n")
        
        for letra in "Digite a opção desejada: ":
            sys.stdout.write(f"{Fore.CYAN}{letra}{Fore.WHITE}")
            sys.stdout.flush()
            time.sleep(0.05)
        escolha = input().strip()

        if escolha == '1':
            Inserir_Dados()
        elif escolha == '2':
            Consulta()
        elif escolha == '3':
            Virar_Cartao()
        elif escolha == '4':
            print(f'\n{Fore.GREEN}✔ PROGRAMA ENCERRADO. Até a próxima!')
            break
        else:
            print(f'\n{Fore.RED}❌ Opção inválida. Por favor, tente novamente.')

if __name__ == "__main__":
    main()