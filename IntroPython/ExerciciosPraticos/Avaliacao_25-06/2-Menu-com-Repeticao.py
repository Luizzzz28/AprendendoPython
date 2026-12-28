'''
2. Menu interativo com repetição (1,11).
Enunciado:
Crie um algoritmo com um menu que permita ao usuário:
1. Inserir um nome em uma lista.
2. Listar os nomes adicionados.
3. Sair do programa.
O programa deve repetir o menu até o usuário escolher a opção de sair.
Objetivo: estruturas de repetição (enquanto), listas e controle com
condicional.
'''

lista_nomes = []
opcao = 0
while opcao != 3:
    #Escolher Operação:
    try:
        print("\n== POSSÍVEIS OPERAÇÕES ==")
        print("\t1. Inserir um nome em uma lista")
        print("\t2. Listar os nomes adicionados")
        print("\t3. Sair")
        opcao = int(input("O que gostaria de fazer: "))
    except ValueError:
        print("Operação inválido, informe um número da operação e tente novamente.")
        continue
    
    #Opção 1 = Inserir um nome em uma lista:
    if opcao == 1:
        novoNome = input("\nInforme um nome para colocar na lista: ")
        lista_nomes.append(novoNome)

        if not novoNome:
            print("\nNenhum nome adicionado, por favor inserir um.")
            print("\tOPERAÇÃO ENCERRADA.")

        else:
            print("\nNome adicionado na lista com sucesso.")
            print("\tOPERAÇÃO ENCERRADA.")

    #Opção 2 - Listar os nomes adicionados:
    elif opcao == 2:
        if not lista_nomes:
            print(f"\nNenhum nome adicionado, por favor inserir um.")
            print("\tOPERAÇÃO ENCERRADA.")
        
        else:
            print("\nLista dos nomes adicionados:")
            for i, nome in enumerate(lista_nomes, start = 1):
                print(f"\t{i}. {nome}")
            print("\n\tOPERAÇÃO ENCERRADA.")

    #Opção 3 - Sair:
    elif opcao == 3:
        print(f"\nObrigado pela sua cooperação!!!")
        print("\tPROGRAMA ENCERRADO.")
        break

    #Opção inválida:
    else:
        print("Opção inválida, tente novamente.")