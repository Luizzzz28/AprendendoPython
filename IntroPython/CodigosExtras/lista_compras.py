'''
Faça um programa que permita ao usuário gerenciar sua lista de compras.
O programa deve oferecer as seguintes opções:

    1. Adicionar item à lista
    2. Remover um item da lista
    3. Remover todos os itens da lista
    4. Exibir lista de compras
    5. Sair

O programa deve estar em loop e só encerra quando o usuário 
escolher a opção de Sair (opção 5) no menu.
Utilizar funções.
'''

#Funções a utilizar:

    #Adicionar item à lista (opção 1):
def adicionar_item(lista):
    item_compra = input("\nInforme o item que deseja adicionar à lista de compras: ").strip().lower()
    #Verifica se o item informado não está vazio - ("item informado")
    if item_compra:
        lista.append(item_compra)
        print(f"\nItem '{item_compra}' adicionado à lista de compras.")
        print("\tOPERAÇÃO ENCERRADA.")

    #Verifica se o item informado está vazio - (" ")
    else:
        print("\nNenhum item informado para adição.")
        print("\tOPERAÇÃO ENCERRADA.")

    #Remover item da lista (opção 2):
def remover_item(lista):
    #Verifica se a lista de compras está vazia para não tentar remover um item inexistente
    if not lista:
        print("\nA lista de compras está vazia, informe um item para adicionar antes da remoção.")
        print("\tOPERAÇÃO ENCERRADA.")
        return None

    #Informar item a ser removido
    item_remover = input("\nInforme o item que deseja remover da lista de compras: ").strip().lower()
    
    #Verifica se o item informado está vazio
    if not item_remover:
        print("\nNenhum item informado para remoção.")
        print("\tOPERAÇÃO ENCERRADA.")
        return None
    
    #Verifica se o item informado está na lista de compras para ser removido
    for item in lista:
        if item.lower() == item_remover:
            lista.remove(item)
            print(f"\nItem '{item}' removido da lista de compras.")
            print("\tOPERAÇÃO ENCERRADA.")
            break
        
    #Verifica se o item informado não está na lista de compras para ser removido
    else:
        print(f"\nItem '{item_remover}' não encontrado na lista de compras.")
        print("\tOPERAÇÃO ENCERRADA.")


    #Remover todos os itens da lista (opção 3):
def remover_todos_itens(lista):
    #Verifica se a lista de compras está vazia para não tentar remover itens inexistentes
    if not lista:
        print("\nA lista de compras já está vazia, não há itens para remover.")
        print("\tOPERAÇÃO ENCERRADA.")
        return None
    
    #Verifica se o usuário deseja realmente remover todos os itens da lista de compras
    confirmacao = input("\nTem certeza que deseja remover todos os itens da lista de compras? (S/N): ").strip().lower()
    if confirmacao == 's' or confirmacao == 'sim': #Para confirmação de remoção de todos os itens
        lista.clear()
        print("\nTodos os itens da lista de compras foram removidos.")
        print("Não há nenhum item na lista.")
        print("\tOPERAÇÃO ENCERRADA.")

    else: #Para escolha incorreta, ou seja, valor inválido ou confirmação == n (não)
        print("\nOperação de remoção de todos os itens da lista de compras cancelada.")
        print("Nenhum item foi removido devido confirmação inválida.")
        print("\n\tOPERAÇÃO ENCERRADA.")

    #Exibir lista de compras (opção 4):
def exibir_lista(lista):
    #Verifica se a lista de compras está vazia para não exibir uma lista vazia
    if not lista:
        print("\nA lista de compras está vazia, informe um item para adicionar antes de exibir a lista.")
        print("\tOPERAÇÃO ENCERRADA.")
        return None

    #Exibe a lista de compras com os itens numerados e informar quantos itens tem no total:
    print("\n== Lista de compras: ==")
    for i, item in enumerate(lista, start = 1):
        print(f"\t{i}: {item}")

    print(f"\nA lista possui {i} itens de compras no total !!!")
    print("\n\tOPERAÇÃO ENCERRADA.")


#Início do programa principal:

opcao = 0
lista_compras = []

while opcao != 5:
    try:
        print("\n=== MENU DE OPÇÕES ===")
        print("\t1. Adicionar item à lista")
        print("\t2. Remover um item da lista")
        print("\t3. Remover todos os itens da lista")
        print("\t4. Exibir lista de compras")
        print("\t5. Sair")

        opcao = int(input("\nEscolha uma opção do menu: "))
    except ValueError:
        print("Operação inválido, informe um número da operação e tente novamente.")
        continue

    #Opção 1 - Adicionar item à lista:
    if opcao == 1:
        print("\n\t== ADICIONAR ITEM À LISTA ==")
        adicionar_item(lista_compras)

    #Opção 2 - Remover item da lista:
    elif opcao == 2:
        print("\n\t== REMOVER ITEM DA LISTA ==")
        remover_item(lista_compras)

    #Opção 3 - Remover todos os itens da lista:
    elif opcao == 3:
        print("\n\t== REMOVER TODOS OS ITENS DA LISTA ==")
        remover_todos_itens(lista_compras)

    #Opção 4 - Exibir lista de compras:
    elif opcao == 4:
        print("\n\t== EXIBIR LISTA DE COMPRAS ==")
        exibir_lista(lista_compras)

    #Opção 5 - Sair:
    elif opcao == 5:
        print(f"\nObrigado pela sua cooperação!!!")
        print("\tPROGRAMA ENCERRADO.\n")
        break

    #Opção inválida:
    else:
        print("Operação inválida, informe um número da operação e tente novamente.")
