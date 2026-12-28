'''
3. Simulador de caixa eletrônico (1,11).
Enunciado:
Implemente um algoritmo que:
 Inicie com saldo de R$ 500.
 Permita ao usuário:
1. Ver saldo
2. Sacar valor (verificando se há saldo suficiente)
3. Depositar valor
4. Sair
Use estruturas de decisão e laço de repetição.
Objetivo: simular interação com estrutura while, if, operações
aritméticas e controle de fluxo.
'''

saldo = 500.00

#Escolher opção em um loop de repetição
opcao = 0
while opcao != 4:
    #Escolher Operação:
    try:
        print("\n== POSSÍVEIS OPERAÇÕES ==")
        print("\t1. Consultar Saldo ")
        print("\t2. Sacar Dinheiro")
        print("\t3. Depositar Saldo")
        print("\t4. Sair")
        opcao = int(input("O que gostaria de fazer: "))
    except ValueError:
        print("Operação inválido, informe um número da operação e tente novamente.")
        continue
    
    #Opção 1 - Consultar Saldo:
    if opcao == 1:
        print(f"\tVocê tem R${saldo:.2f} disponível.")
        print("\nOPERAÇÃO ENCERRADA.")

    #Opção 2 - Sacar Dinheiro:
    elif opcao == 2:
        try:
            novoValor = float(input("\nInforme o valor a seja sacado: "))
        except ValueError:
            print("Valor de saque inválido. Tente novamente.")
            print("\nOPERAÇÃO ENCERRADA.")
            continue

        if novoValor <= 0:
            print("Nenhum valor sacado. Informe um valor positivo.")
            continue

        if novoValor <= saldo:
            saldo -= novoValor
            print("Valor sacado com sucesso.")
            print("\nOPERAÇÃO ENCERRADA.")
        else:
            print("Saldo Insulficiente, tente novamente.")
            print("\nOPERAÇÃO ENCERRADA.")

        #Opção 3 - Depositar Saldo:
    elif opcao == 3:
        try:
            novoValor = float(input("\nInforme o valor a seja depositado: "))
        except ValueError:
            print("Valor de depósito inválido. Tente novamente.")
            print("\nOPERAÇÃO ENCERRADA.")
            continue

        if novoValor > 0:
            saldo += novoValor
            print("Valor depositado com sucesso.")
            print("\nOPERAÇÃO ENCERRADA.")
        else:
            print("Nenhum valor depositado. Informe um valor positivo.")
            print("\nOPERAÇÃO ENCERRADA.")
            continue

        #Opção 4 - Sair:
    elif opcao == 4:
        print(f"\nObrigado pela sua cooperação!!!")
        print("\tPROGRAMA ENCERRADO.")
        break

    #Opção inválida:
    else:
        print("Opção inválida, tente novamente.")