from colorama import Fore, Style, init
init(autoreset=True)

class Pessoa:
    def __init__(self,Nome,gasto_total):
        self.Nome = Nome
        self.gasto_total = gasto_total


    def falar(self):
        return f'''\n{Fore.CYAN}{self.Nome}{Fore.WHITE} tem um gasto total de {Fore.GREEN}R${self.gasto_total:,.2f}{Fore.WHITE}'''
    
