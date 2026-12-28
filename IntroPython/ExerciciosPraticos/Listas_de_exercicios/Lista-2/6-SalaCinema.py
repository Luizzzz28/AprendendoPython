'''
6. Escreva um programa em Python que simule o controle de
uma sala de cinema. O cinema possui 10 assentos
numerados de 1 a 10, e o programa deve manter uma lista de
ocupação dos assentos (com valores booleanos, onde True
indica ocupado e False indica livre). O usuário poderá
interagir com o sistema por meio de um menu com as
seguintes opções:

1. Reservar um assento

2. Liberar um assento

3. Mostrar mapa de ocupação (exibindo quais assentos
estão ocupados e quais estão livres)

4. Sair

O programa deve impedir a reserva de assentos já ocupados
e a liberação de assentos que já estão livres. 
Utilizar função.
'''

#Funções a utilizar:
    #1 - Reservar um assento:
def reservar_assento(assentos):
    try:
        print("\t== RESERVA DE ASSENTO ==")
        num_assento = int(input("\nInforme o número do assento desejado: "))
    except ValueError:
        print("Valor de assento inválido. Utilize um número inteiro correspondente e Tente novamente.")
        print("\tOPERAÇÃO ENCERRADA.")
        return
    
    #Validar se o número do assento está entre 1 a 10:
    if num_assento < 1 or num_assento > len(assentos):
        print("Assento inválido. Escolha entre 1 e 10 para reserva do assento.")
        print("\tOPERAÇÃO ENCERRADA.")
        return
    
    #Converter o número do assento para indice, ou seja, posição da lista - assentos_cinema[]
    indice = num_assento - 1

    #Verificar se o assento está livre ou ocupado para reserva:
    if assentos[indice] == False: #Se assento está livre.
        assentos[indice] =  True
        print(f"Assento n° {num_assento} reservado com sucesso.")
        print("\tOPERAÇÃO ENCERRADA.")
        
    else: #Se assento está ocupado.
        print(f"Assento n° {num_assento} já está ocupado. Reserve outro n° de assento.")
        print("\tOPERAÇÃO ENCERRADA.")
        

    #2 - Liberar um assento:
def liberar_assento(assentos):
    try:
        print("\t== LIBERAÇÃO DE ASSENTO ==")
        num_assento = int(input("\nInforme o número do assento a liberar: "))
    except ValueError:
        print("Valor de assento inválido. Utilize um número inteiro correspondente e tente novamente.")
        print("\tOPERAÇÃO ENCERRADA.")
        return
    
    #Validar se o número do assento está entre 1 a 10:
    if num_assento < 1 or num_assento > len(assentos):
        print("Assento inválido. Escolha assentos entre 1 e 10 para liberação do assento.")
        print("\tOPERAÇÃO ENCERRADA.")
        return
    
    #Converter o número do assento para indice, ou seja, posição da lista - assentos_cinema[]
    indice = num_assento - 1

    #Verificar se o assento está livre ou ocupado para liberação:
    if assentos[indice]:
        assentos[indice] = False #Se estiver ocupado.
        print(f"Assento n° {num_assento} liberado com sucesso.")
        print("\tOPERAÇÃO ENCERRADA.")

    else: #Se já estiver livre.
        print(f"Assento n° {num_assento} já está livre.")
        print("\tOPERAÇÃO ENCERRADA.")


    #3 - Mostrar mapa de ocupação (exibindo quais assentos estão ocupados e quais estão livres):
def mostrar_assentos(assentos):
    print("\t== MAPA DE OCUPAÇÃO DOS ASSENTOS ==")
    print("\nMapa de ocupação dos assentos:")
    for i, ocupado in enumerate(assentos, start=1):
        if ocupado:
            status = "Ocupado"
        else:
            status = "Livre"

        print(f"\tAssento {i}: {status}")

    print("\nOPERAÇÃO ENCERRADA.")


#Início do programa:

opcao = 0
assentos_cinema = [False, False, False, False, False, False, False, False, False, False] #10 Falses

while opcao != 4:
    #Escolher Operação:
    try:
        print("\n== POSSÍVEIS OPERAÇÕES ==")
        print("\t1. Reservar um assento")
        print("\t2. Liberar um assento")
        print("\t3. Mostrar todos os assentos")
        print("\t4. Sair")
        opcao = int(input("\nO que gostaria de fazer: "))
    except ValueError:
        print("Operação inválido, informe um número da operação e tente novamente.")
        continue

    #Opção 1 - Reservar um assento:
    if opcao == 1:
        reservar_assento(assentos_cinema)

    #Opção 2 - Liberar um assento:
    elif opcao == 2:
        liberar_assento(assentos_cinema)

    #Opção 3 - Mostrar todos os assentos:
    elif opcao == 3:
        mostrar_assentos(assentos_cinema)

    #Opção 4 - Sair:
    elif opcao == 4:
        print("\nObrigado pela sua cooperação!!!")
        print("\tPROGRAMA ENCERRADO.")
        break

    #Opção Inválida:
    else:
        print("Opção inválida, tente novamente.")