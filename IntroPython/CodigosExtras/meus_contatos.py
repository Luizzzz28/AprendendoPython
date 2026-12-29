'''
Crie um programa python que utilize dicionários para armazenar informações de contatos.
O contato deve conter informações como nome, telefone e email.
O programa deve permitir operações de acordo com as operações abaixo:

1. adicionar contato
2. remover contato por meio da numeração do nome a ser mostrado no programa
3. atualizar ou modificar contato (nome, telefone ou email)
4. exibir a lista completa de contatos
5. buscar contato por meio da numeração do nome a ser mostrado no programa
6. Sair

O programa deve ser interativo, permitindo que o usuário realiza as operações quando quiser, até que
ele escolha a opção de sair, encerrando o programa.
Utilizar funções
'''

#Importações específicas:
import sys

#Funções a utilizar:

    #Opção 1: Adicionar contato
def adicionar_contato(contatos):
    #Inserir os dados do contato:
    nome = input("Digite o nome do contato: ") .strip() .lower()
    telefone = input("Digite o telefone do contato: ") .strip()
    email = input("Digite o email do contato: ") .strip() .lower()

    #Verificar se nome, telefone e email não estão vazios (digitados corretamente):
    if not nome or not telefone or not email:
        print("\nErro: Todos os campos são obrigatórios, nenhum pode estar vazio.")
        print("Contato não adicionado devido a dados inválidos. Tente novamente.\n")
        print("\tOPERAÇÃO ENCERRADA.")
        return

    #Verificar se o nome do contato não possui nenhum número (int ou float):
    if nome.isdigit():
        print("\nErro: Você não é um número, seu tonto.")
        print("Contato não adicionado devido a dados inválidos. Tente novamente.\n")
        print("\tOPERAÇÃO ENCERRADA.")
        return

    #Verificar se o telefone do contato não possui nenhuma letra (apenas números e caracteres especiais permitidos):
    if not telefone.replace("-", "").replace("(", "").replace(")", "").replace(" ", "").isdigit():
        print("\nErro: O telefone deve conter apenas números e caracteres especiais permitidos.")
        print("Contato não adicionado devido a dados inválidos. Tente novamente.\n")
        print("\tOPERAÇÃO ENCERRADA.")
        return

    #Adicionar o contato ao dicionário de contatos:
    contatos[nome] = {"Nome": nome, "Telefone": telefone, "Email": email}

    print(f"\nContato {nome.title()} adicionado com sucesso!")
    print(f"Dados do contato: {contatos[nome]}\n")
    print("\tOPERAÇÃO ENCERRADA.")

    #Opção 2: Remover contato por numeração:
def remover_contato(contatos):
    #Verificar se existem contatos cadastrados:
    if not contatos:
        print("Não há contatos cadastrados.")
        print("Não é possível remover contatos devido à inexistência de contatos cadastrados.\n")
        print("\tOPERAÇÃO ENCERRADA.")
        return

    #Exibir a lista de contatos com numeração:
    print("Lista de contatos disponíveis:")
    for i, nome in enumerate(contatos, start = 1):
        print(f"{i}. {nome.title()}")

    #Solicitar a numeração do contato a ser removido:
    try:
        nome_idx = int(input("\nEscolha a específica numeração 'ID' do contato a ser removido: ")) - 1
        #Verificar se a numeração é válida:
        if nome_idx < 0 or nome_idx >= len(contatos):
            print("\nErro: Numeração do contato inválido.")
            print("Informe a numeração do contato corretamente para remover o contato.")
            print("Contato não removido devido a dados inválidos. Tente novamente.\n")
            print("\tOPERAÇÃO ENCERRADA.")
            return
        
        #Exibir o contato a ser removido e solicitar confirmação:
        print("\n!!! CONTATO SELECIONADO !!!")
        print(f"Contato a ser removido: {list(contatos.keys())[nome_idx].title()}")
        print(f"Dados do contato: {contatos[list(contatos.keys())[nome_idx]]}")

        print("\nATENÇÃO, VOCÊ ESTÁ PRESTE A REMOVER UM CONTATO. APÓS FEITO NÃO PODERÁ SER RECUPERADO !!!")
        confirmacao = input("Tem certeza que deseja remover este contato? (S/N): ").strip().lower()
        if confirmacao == 's' or confirmacao == 'sim': #Para confirmar remoção de dados
            nome_remover = list(contatos.keys())[nome_idx]
            del contatos[nome_remover]
            print("\n!!! CONTATO REMOVIDO !!!")
            print(f"Contato {nome_remover.title()} removido com sucesso")
            print("\tOPERAÇÃO ENCERRADA.")

        else: #Para não confirmar remoção de dados devido ser negado ou dados inválidos
            print("\n!!! REMOÇÃO CANCELADA !!!")
            print("Remoção de contato cancelada pelo usuário.")
            print("\tOPERAÇÃO ENCERRADA.")

    except ValueError:
        print("\nErro: Entrada inválida. Por favor, digite um número válido.")
        print("Contato não removido devido a dados inválidos. Tente novamente.\n")
        print("\tOPERAÇÃO ENCERRADA.")
        return

    #Opção 3: Atualizar ou modificar contato
def atualizar_contato(contatos):
    #Verificar se existem contatos cadastrados:
    if not contatos:
        print("Não há contatos cadastrados.")
        print("Não é possível atualizar contatos devido à inexistência de contatos cadastrados.\n")
        print("\tOPERAÇÃO ENCERRADA.")
        return

    #Incluir uma confirmação para permitir que o usuário realmente deseja atualizar o contato:
    print("ATENÇÃO, VOCÊ ESTÁ PRESTE A MODIFICAR UM CONTATO. APÓS FEITO NÃO PODERÁ SER RECUPERADO !!!")
    confirmacao = input("Tem certeza que deseja atualizar o contato? (S/N): ").strip().lower()
    if confirmacao == 's' or confirmacao == 'sim': #Para permitir a atualização
        pass

    else: #Para não permissão
        print("\nAtualização de contato cancelada pelo usuário.")
        print("\tOPERAÇÃO ENCERRADA.")
        return

    print("!!! TUDO BEM, VAMOS COMEÇAR !!!")

    #Solicitar o nome do contato a ser atualizado:
    nome_original = input("\nInforme o nome do contato que deseja atualizar: ").strip().lower()

    #Verificar se o nome do contato não foi informado (vazio):
    if not nome_original:
        print("\nNenhum nome informado para atualização.")
        print("Informe o nome do contato corretamente para atualizar os dados do contato.\n")
        print("\tOPERAÇÃO ENCERRADA.")
        return

    #Verificar se o contato existe:
    if nome_original not in contatos:
        print("\n!!! IDENTIFICAMOS UMA FALHA !!!")
        print(f"Contato {nome_original.title()} não encontrado.")
        print("Informe o nome do contato corretamente para atualizar os dados do contato.\n")
        print("\tOPERAÇÃO ENCERRADA.")
        return

    # Exibir os dados atuais do contato:
    print("\n!!! CONTATO ENCONTRADO !!!")
    print(f"Dados atuais do contato {nome_original.title()}:")
    for campo, valor in contatos[nome_original].items():
        print(f"\t{campo}: {valor}")

    # Solicitar os novos dados do contato:
    print("\nInforme os novos dados do contato (Obs: pressione Enter sem digitar nada para manter o valor atual):")
    nome_novo = input("Nome: ").strip().lower()
    telefone = input("Telefone: ").strip()
    email = input("Email: ").strip().lower()

    #Verificar se o nome do contato não possui nenhum número (int ou float):
    if nome_novo and nome_novo.isdigit():
        print("\nErro: Você não é um número, seu tonto.")
        print("Contato não atualizado devido a dados inválidos. Tente novamente.\n")
        print("\tOPERAÇÃO ENCERRADA.")
        return

    #Verificar se o telefone do contato não possui nenhuma letra (apenas números e caracteres especiais permitidos):
    if telefone and not telefone.replace("-", "").replace("(", "").replace(")", "").replace(" ", "").isdigit():
        print("\nErro: O telefone deve conter apenas números e caracteres especiais permitidos.")
        print("Contato não atualizado devido a dados inválidos. Tente novamente.\n")
        print("\tOPERAÇÃO ENCERRADA.")
        return

    #Atualizar nome, se houver um novo nome fornecido, caso contrário, manter o nome original:
    if nome_novo:
        contatos[nome_novo] = contatos.pop(nome_original)  # Atualiza o nome do contato
        nome_atual = nome_novo  # Atualiza a variável nome para o novo nome

    else:
        nome_atual = nome_original  # Mantém o nome original se não for fornecido um novo nome

    #Atualizar campo "Nome" do dicionário do contato:
    contatos[nome_atual]["Nome"] = nome_atual  # Atualiza o campo "Nome" do contato

    if telefone:
        contatos[nome_atual]["Telefone"] = telefone #Atualiza o telefone do contato, mantendo o valor antigo se não for fornecido

    if email:
        contatos[nome_atual]["Email"] = email #Atualiza o email do contato, mantendo o valor antigo se não for fornecido

    #Mostrar contato atualizado e modificado
    print("\n!!! CONTATO ATUALIZADO !!!")
    print(f"Contato {nome_atual.title()} atualizado com sucesso!")
    print(f"Dados atualizados: {contatos[nome_atual]}\n")
    print("\tOPERAÇÃO ENCERRADA.")

    #Opção 4: Exibir lista completa de contatos
def exibir_contatos(contatos):
    #Verificar se existem contatos cadastrados:
    if not contatos:
        print("Não há contatos cadastrados.")
        print("Informe um contato para adicionar antes de exibir a lista de contatos completo.\n")
        print("\tOPERAÇÃO ENCERRADA.")
        return

    #Exibir todos os contatos cadastrados em uma tabela:
    print("Lista completa de contatos\n")
    print(f"{'\tNOME':^16} {'TELEFONE':^15} {'EMAIL':^25}")
    print("-" * 70)

    for info in contatos.values():
        print(f" {info['Nome'].title():<16} {info['Telefone']:<17} {info['Email']:<25}")

    print("\n\tOPERAÇÃO ENCERRADA.")

    #Opção 5: Buscar contato por numeração:
def buscar_contato(contatos):
    #Verificar se existem contatos cadastrados:
    if not contatos:
        print("Não há contatos cadastrados.")
        print("Não é possível buscar contato devido à inexistência de contatos cadastrados.\n")
        print("\tOPERAÇÃO ENCERRADA.")
        return

    #Exibir a lista de contatos com numeração:
    print("Lista de contatos disponíveis:")
    for i, nome in enumerate(contatos, start = 1):
        print(f"{i}. {nome.title()}")    

    #Solicitar a numeração do contato a ser busco:
    try:
        nome_idx = int(input("\nEscolha a específica numeração 'ID' do contato a ser busco: ")) - 1
        #Verificar se a numeração é inválida, ou seja, se o ID está presente na lista:
        if nome_idx < 0 or nome_idx >= len(contatos):
            print("\nErro: Numeração do contato inválido.")
            print("Informe a numeração do contato corretamente para busca do contato.")
            print("Contato não reconhecido. Tente novamente.\n")
            print("\tOPERAÇÃO ENCERRADA.")
            return

        #Exibir o contato encontrado após selecionar numeração:
        print("\n!!! CONTATO ENCONTRADO !!!")
        print(f"Contato: {list(contatos.keys())[nome_idx].title()}")
        print(f"Dados do contato: {contatos[list(contatos.keys())[nome_idx]]}\n")
        print("\tOPERAÇÃO ENCERRADA.")

    except ValueError:
        print("\nErro: Entrada inválida. Por favor, digite um número válido.")
        print("Contato não reconhecido devido a dados inválidos. Tente novamente.\n")
        print("\tOPERAÇÃO ENCERRADA.")
        return


#Início do programa
opcao = 0
contatos = {}

#Loop principal do programa para usuário realizar operações:
while True:
    try:
        print("\n\t== POSSIVEIS OPÇÕES ==\n")
        print("1. Adicionar contato")
        print("2. Remover contato")
        print("3. Atualizar contato")
        print("4. Exibir lista completa de contatos")
        print("5. Buscar contato")
        print("6. Sair")
        opcao = input("\nO que gostaria de fazer: ")

    except KeyboardInterrupt:
        print("KeyboardInterrupt detectado.")
        print("\n\tPROGRAMA INTERROMPIDO PELO USUÁRIO.")
        print("\nSaindo do programa de contatos...")
        print("Isso é tudo !!! Obrigado por utilizar o programa de contatos.\n")
        sys.exit("\tFIM DO PROGRAMA.\n")

    #Opção 1 - Adicionar contato
    if opcao == "1":
        print("\n\t== ADICIONAR CONTATO ==\n")
        adicionar_contato(contatos)
        
    #Opção 2 - Remover contato
    elif opcao == "2":
        print("\n\t== REMOVER CONTATO ==\n")
        remover_contato(contatos)

    #Opção 3 - Atualizar contato
    elif opcao == "3":
        print("\n\t== ATUALIZAR CONTATO ==\n")
        atualizar_contato(contatos)

    #Opção 4 - Exibir lista completa de contatos
    elif opcao == "4":
        print("\n\t== LISTA COMPLETA DE CONTATOS ==\n")
        exibir_contatos(contatos)

    #Opção 5 - Buscar contato por nome
    elif opcao == "5":
        print("\n\t== BUSCAR CONTATO ==\n")
        buscar_contato(contatos)

    #Opção 6 - Sair
    elif opcao == "6":
        print("Saindo do programa de contatos...")
        print("Isso é tudo !!! Obrigado por utilizar o programa de contatos.\n")
        sys.exit("\tFIM DO PROGRAMA.\n")

    #Opção inválida
    else:
        print("Opção inválida. Por favor, escolha uma opção válida com base nas opções disponíveis.")