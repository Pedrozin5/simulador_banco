# Simulador de banco 

import time
import json
import os

# Criando um arquivo para armazenar os usuários de forma que eu não perca os registros a cada execução

arquivo_usuarios = "users.json"


# Funcao para carregar os usuários
def carregar_usuarios():
    if os.path.exists(arquivo_usuarios):
        with open(arquivo_usuarios, "r") as f:
            return json.load(f) # para retornar o dicionario carregado
        
    else: 
        return {} # Se não existir, retorna vazio 
    
# Funcao para salvar os usuários
def salvar_usuarios(lista_usuarios):
    with open(arquivo_usuarios, "w") as f:
        json.dump(lista_usuarios, f, indent=4) # indent para deixar legível


lista_usuarios = carregar_usuarios()


def menu_inicial():
    # Iniciar o loop do menu
    os.system('cls' if os.name == 'nt' else 'clear') # limpa a tela quando volta pro menu
    while True:
        print("------- Bem Vindo ao Simulador de Banco ! -------")
        print("1. Criar conta \n2. Fazer Login \n3. Sair")

        # Input da opção desejada
        try : 
            opcao = int(input("Selecione uma opção: "))
        except ValueError: 
            print("Insira um número válido")
            continue

        # Guiar para a opção escolhida
        if opcao == 1: 
            criar_conta()

        elif opcao == 2:
            fazer_login()

        elif opcao == 3: 
            print("\nObrigado por usar o simulador de banco. Volte sempre !")
            print("Encerrando o programa...")
            time.sleep(3)
            quit()

        else: 
            print("Insira uma opção válida")


def criar_conta():
    os.system('cls' if os.name == 'nt' else 'clear')
    while True:
        print("Digite '0' a qualquer momento para voltar ao menu inicial.")
        user = input("Digite o nome de usuário: ")
        if user == '0':
            break

        # Verifica se o usuário já existe
        if user in lista_usuarios:
            print("Esse usuário já existe, tente efetuar o login ou digite outro nome.")

        else:
        # Caso não exista, verifica se as senhas coincidem
            senha1 = input("Nome de usuário válido, agora digite a senha: ")
            if senha1 == '0':
                break

            senha2 = input("Digite a senha novamente: ")
            if senha2 == '0':
                break
            if senha1 != senha2:
                print("As senhas não coincidem, tente novamente.")

            else:
                lista_usuarios[user] = {"senha" : senha1, "saldo": 0}
                salvar_usuarios(lista_usuarios)
                print("Conta criada com sucesso !")
                break



def fazer_login():
    os.system('cls' if os.name == 'nt' else 'clear')
    while True:
        print("Pressione '0' para voltar ao menu inicial.")
        user = input("Digite o nome de usuário: ")
        if user == '0':
            break

        senha = input("Digite a senha: ")
        if senha == '0':
            break
        
        if user in lista_usuarios:
            if lista_usuarios[user]["senha"] == senha:
                print("Login realizado com sucesso")
                menu(user)
                break
            
            elif lista_usuarios[user]["senha"] != senha:
                print("Senha incorreta. Tente novamente.")
            
        elif user not in lista_usuarios:
            print("Usuário não encontrado. Tente novamente.\n")



def menu(user):
    os.system('cls' if os.name == 'nt' else 'clear')
    while True:
        print("------- Menu -------")
        print("1. Depositar \n2. Sacar \n3. Verificar saldo \n4. Fazer logout.")

        try:
            opcao = int(input("Selecione uma opção: "))
        except ValueError:
            print("Selecione uma opção válida.")
            continue

        if opcao == 1: 
            try: 
                deposito = float(input("Digite o valor do depósito: "))
            except ValueError:
                print("Insira um número válido.")
                continue

            if deposito >= 0: 
                lista_usuarios[user]["saldo"] += deposito
                salvar_usuarios(lista_usuarios)
                print("\nDepósito realizado com sucesso !")
                print(f'Saldo atual: R${lista_usuarios[user]["saldo"]:.2f}\n')
            
            else:
                print("O valor do depósito deve ser positivo.")

        elif opcao == 2:
            try: 
                saque = float(input("Digite o valor do saque: "))
            except ValueError: 
                print("Digite um valor válido.")
                continue

            if saque <= lista_usuarios[user]["saldo"]:
                lista_usuarios[user]["saldo"] -= saque
                salvar_usuarios(lista_usuarios)
                print("\nSaque realizado com sucesso")
                print(f'Saldo atual: R${lista_usuarios[user]["saldo"]:.2f}\n')

            else:
                print("Saldo insuficiente para realizar o saque.\n")

        elif opcao == 3:
            print(f'Saldo atual: R${lista_usuarios[user]["saldo"]:.2f}\n')
        
        elif opcao == 4:
            print("Logout realizado com sucesso. Até logo !")
            print('Voltando ao menu...')
            for i in range (3, 0, -1):
                print(f'{i} segundos restantes  ', end="\r")
                time.sleep(1)
            break

if __name__ == "__main__":
    menu_inicial()