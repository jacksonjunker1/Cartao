import os
from classe_Pessoa import Pessoa
from conexao_SQL import conexao_sql
from colorama import Fore, Style, init

# Inicializa o colorama
init(autoreset=True)

def Inserir_Dados():

    while True:
        conexao = conexao_sql()
        cursor = conexao.cursor()
        try:
            # Limpa o console para cada nova inserção
            os.system('cls' if os.name == 'nt' else 'clear')

            # Cabeçalho estilizado
            print(Fore.MAGENTA + Style.BRIGHT + '┌' + '─' * 58 + '┐')
            print(Fore.MAGENTA + Style.BRIGHT + '│' + Fore.CYAN + Style.BRIGHT + ' ' * 19 + 'PAINEL DE LANÇAMENTOS' + ' ' * 18 + Fore.MAGENTA + '│')
            print(Fore.MAGENTA + Style.BRIGHT + '└' + '─' * 58 + '┘\n')

            # Inputs
            nome = input(Fore.CYAN + "👤 Nome do Responsável: " + Fore.WHITE).capitalize()
            valor = float(input(Fore.GREEN + "💰 Valor do Gasto (R$): " + Fore.WHITE))
            descricao = input(Fore.CYAN + "📝 Descrição/Motivo: " + Fore.WHITE)
            data_compra = input(Fore.GREEN + "📅 Data da Compra (DD/MM/AAAA): " + Fore.WHITE)
            qnt_parcelas = int(input(Fore.CYAN + "🔢 Qtd. Total de Parcelas: " + Fore.WHITE))
            parcelas_pagas = int(input(Fore.GREEN + "✅ Qtd. de Parcelas já Pagas: " + Fore.WHITE))

            # Lógica de campos nulos
            if qnt_parcelas == 0:
                qnt_parcelas = None
                parcelas_pagas = None

            # Busca o ID no banco
            query_busca = "SELECT ID_Usuario FROM Tb_Usuario WHERE nome LIKE ?"
            cursor.execute(query_busca, (f'%{nome}%',))
            resultado = cursor.fetchone()

            if resultado:
                id_usuario = resultado[0]
                query_insert = '''
                    INSERT INTO Tb_Cartao (ID_Usuario, Nome, Valor, Descricao, Data_Compra, Qtd_Parcelas, Parcelas_Paga)
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                '''
                cursor.execute(query_insert, (id_usuario, nome, valor, descricao, data_compra, qnt_parcelas, parcelas_pagas))
                
                conexao.commit()
                print(f'\n{Fore.GREEN}{Style.BRIGHT}✔ SUCESSO:{Fore.WHITE} Dados integrados ao Cartão Licerio!')
            else:
                print(f'\n{Fore.RED}{Style.BRIGHT}❌ ERRO:{Fore.WHITE} Usuário "{nome}" não encontrado.')

        except Exception as e:
            conexao.rollback()
            print(f'\n{Fore.RED}{Style.BRIGHT}❌ ERRO CRÍTICO NO SISTEMA: {e}')

        # Pergunta de continuação (Sair ou Continuar)
        print(f'\n{Fore.YELLOW}{Style.BRIGHT}❓ PERGUNTA:')
        escolha = input(
            Fore.WHITE + "Deseja realizar um novo cadastro? [" + 
            Fore.GREEN + Style.BRIGHT + "S" + 
            Fore.WHITE + "/" + 
            Fore.RED + Style.BRIGHT + "N" + 
            Fore.WHITE + "]: "
        ).strip().upper()

        if escolha != 'S':
            print(f'\n{Fore.CYAN}{Style.BRIGHT}Saindo do sistema... Até logo, Jackson!')
            break
        
        # Fecha recursos após sair do loop
        cursor.close()
        conexao.close()
        print(Fore.BLACK + Style.BRIGHT + 'Conexão encerrada permanentemente.')

    return nome, valor, descricao, data_compra, qnt_parcelas, parcelas_pagas