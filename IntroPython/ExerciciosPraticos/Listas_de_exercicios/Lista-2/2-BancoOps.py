'''
2. Faça um programa em Python que simula as operações de
um banco. O programa deve apresentar um menu com as
seguintes opções:

1. Depositar (O programa deve pedir o valor a ser
depositado e somá-lo ao saldo)

2. Sacar (O programa deve pedir o valor a ser sacado e
subtrair do saldo, desde que o valor seja menor ou igual
ao saldo disponível)

3. Consultar Saldo (O programa deve exibir o saldo
atual)

4. Sair (O programa termina)

O programa deve manter um saldo inicial de R$ 1000,00
e permitir ao usuário realizar depósitos e saques até que
ele escolha a opção "Sair".
'''

saldo = 1000.00

#Escolher opção em um loop de repetição
opcao = 0
while opcao != 4:
    #Escolher Operação:
    try:
        print("\n== POSSÍVEIS OPERAÇÕES ==")
        print("\t1. Depositar Saldo")
        print("\t2. Sacar Dinheiro")
        print("\t3. Consultar Saldo")
        print("\t4. Sair")
        opcao = int(input("O que gostaria de fazer: "))
    except ValueError:
        print("Operação inválido, informe um número da operação e tente novamente.")
        continue
    
    #Opção 1 - Depositar Saldo:
    if opcao == 1:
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


    #Opção 3 - Consultar Saldo:
    elif opcao == 3:
        print(f"\tVocê tem R${saldo:.2f} disponível.")

    #Opção 4 - Sair:
    elif opcao == 4:
        print(f"\nObrigado pela sua cooperação!!!")
        print("\tPROGRAMA ENCERRADO.")
        break

    #Opção inválida:
    else:
        print("Opção inválida, informe o numero da operação e tente novamente.")