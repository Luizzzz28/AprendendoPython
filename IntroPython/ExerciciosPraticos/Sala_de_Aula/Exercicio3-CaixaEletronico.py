'''
● Crie um programa que simule o funcionamento de um caixa
eletrônico. O usuário inicia com um saldo fictício e pode
realizar as seguintes operações através de um menu
interativo:
1. Consultar saldo
2. Depositar dinheiro
3. Sacar dinheiro
4. Sair
● O programa deve repetir o menu até o usuário escolher a opção 4 (sair).
Utilizar função
'''

# Importar módulo sys
import sys

    #Funções a utilizar:

#Função consultar saldo - opção 1
def consultar_saldo(saldo):
    print("\t\n=== CONSULTA DE SALDO ===")
    print(f"\nSaldo atual: R$ {saldo:.2f}")
    print("\tOPERAÇÃO ENCERRADA.")
    return saldo


#Função depositar dinheiro - opção 2
def depositar_dinheiro(saldo):
    print("\t\n=== DEPÓSITO DE DINHEIRO ===")
    try:
        novoValor = float(input("\nInforme o valor a seja depositado: "))
    except ValueError:
        print("\nValor de depósito inválido. Tente novamente.")
        print("\tOPERAÇÃO ENCERRADA.")
        return saldo

    if novoValor > 0:
        saldo += novoValor
        print("Valor depositado com sucesso.")
        print("\tOPERAÇÃO ENCERRADA.")
        return saldo

    else:
        print("Nenhum valor depositado. Informe um valor positivo.")
        print("\tOPERAÇÃO ENCERRADA.")
        return saldo


#Função sacar dinheiro - opção 3
def sacar_dinheiro(saldo):
    print("\t\n=== SAQUE DE DINHEIRO ===")
    try:
        novoValor = float(input("\nInforme o valor a seja sacado: "))
    except ValueError:
        print("\nValor de saque inválido. Tente novamente.")
        print("\tOPERAÇÃO ENCERRADA.")
        return saldo
    
    if novoValor <= 0:
        print("Nenhum valor sacado. Informe um valor positivo.")
        print("\tOPERAÇÃO ENCERRADA.")
        return saldo

    if novoValor <= saldo:
        saldo -= novoValor
        print("Valor sacado com sucesso.")
        print("\tOPERAÇÃO ENCERRADA.")
        return saldo
        
    else:
        print("Saldo Insulficiente para saque, tente novamente.")
        print("\tOPERAÇÃO ENCERRADA.")
        return saldo


#Início do programa:

#Informar saldo inicial e nome do usuário
print("\t=== Bem-vindo ao Caixa Eletrônico! ===")
try:
    saldo = float(input("Informe o saldo inicial: "))
except ValueError:
    print("Erro: Saldo inicial inválido. Informe um valor numérico correspondente e tente novamente.\n")
    print("\tFIM DO PROGRAMA.")
    sys.exit("== Programa encerrado devido a erro de entrada ==\n")

nome = input("Informe seu nome: ")
if nome.strip() == "":
    print("Erro: Nome inválido. Informe seu nome válido e tente novamente.\n")
    print("\tFIM DO PROGRAMA.")
    sys.exit("== Programa encerrado devido a erro de entrada ==\n")

print(f"\nBEM-VINDO {nome}! Esse é seu caixa eletrônico, estamos felizes em atendê-lo.")

#Escolher opção em um loop de repetição
opcao = 0

while opcao != 4:
    #Escolher Operação:
    try:
        print("\n== POSSÍVEIS OPERAÇÕES ==")
        print("\t1. Consultar Saldo")
        print("\t2. Depositar Dinheiro")
        print("\t3. Sacar Dinheiro")
        print("\t4. Sair")
        opcao = int(input("O que gostaria de fazer: "))
    except ValueError:
        print("Operação inválida, informe um número da operação e tente novamente.")
        continue

    #Opção 1 - Consultar Saldo:
    if opcao == 1:
        saldo = consultar_saldo(saldo)

    #Opção 2 - Depositar Dinheiro:
    elif opcao == 2:
        saldo = depositar_dinheiro(saldo)

    #Opção 3 - Sacar Dinheiro:
    elif opcao == 3:
        saldo = sacar_dinheiro(saldo)

    #Opção 4 - Sair:
    elif opcao == 4:
        print("\nObrigado pela sua cooperação!!!")
        print("\tPROGRAMA ENCERRADO.")
        break

    #Opção inválida:
    else:
        print("Opção inválida, informe um número da operação e tente novamente.")
