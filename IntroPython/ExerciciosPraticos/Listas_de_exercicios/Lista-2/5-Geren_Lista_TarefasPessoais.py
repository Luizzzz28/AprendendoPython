'''
5. Você foi contratado para desenvolver um pequeno sistema de
gerenciamento de uma lista de tarefas pessoais. Escreva um
programa em Python que utilize um menu interativo para
permitir ao usuário as seguintes opções:

1. Adicionar uma nova tarefa
2. Listar todas as tarefas
3. Remover uma tarefa pelo nome
4. Sair do programa

O programa deve manter as tarefas em uma lista e permitir
que o usuário realize várias operações até optar por sair.
Utilizar função.
'''

#Funções a utilizar:
    #1 - Função para Adicionar uma nova tarefa:
def adicionar_tarefa():
    descricao_tarefa = input("\nDigite a descrição da tarefa para adicionar: ").strip().lower()
    if descricao_tarefa:
        minhas_tarefas.append(descricao_tarefa)
        print("\nTarefa adicionada com sucesso.")
        print("\tOPERAÇÃO ENCERRADA.")
        
    else:
        print("\nNenhuma tarefa adicionada.")
        print("\tOPERAÇÃO ENCERRADA.")


    #2 - Função para Listar todas as tarefas:
def listar_tarefas():
    if len(minhas_tarefas) == 0:
        print("\nNenhuma tarefa cadastrada.")
        print("\tOPERAÇÃO ENCERRADA.")

    else:
        print("\nMinha lista de tarefas:")
        for i, tarefa in enumerate(minhas_tarefas, start = 1):
            print(f"\t{i}: {tarefa}")

    print("\n\tOPERAÇÃO ENCERRADA.")


    #3 - Função para Remover uma tarefa pelo nome:
def remover_tarefa():
    tarefa_remover = input("\nDigite a descrição da tarefa para remoção: ").strip().lower()
    if not tarefa_remover:
        print("\nNenhuma tarefa informada.")
        print("\tOPERAÇÃO ENCERRADA.")
        return

    for tarefa in minhas_tarefas:
        if tarefa.lower() == tarefa_remover:
            minhas_tarefas.remove(tarefa)
            print("\nTarefa removida com sucesso.")
            print("\tOPERAÇÃO ENCERRADA.")
            break
        
    else:
        print("\nTarefa não encontrada.")
        print("\tOPERAÇÃO ENCERRADA.")


#Inicio do programa:

opcao = 0
minhas_tarefas = []

while opcao != 4:
    #Escolher Operação:
    try:
        print("\n== POSSÍVEIS OPERAÇÕES ==")
        print("\t1. Adicionar uma nova tarefa")
        print("\t2. Listar todas as tarefas")
        print("\t3. Remover tarefa pelo nome")
        print("\t4. Sair")
        opcao = int(input("O que gostaria de fazer: "))
    except ValueError:
        print("Operação inválido, informe um número da operação e tente novamente.")
        continue

    #Opção 1 - Adicionar nova tarefa:
    if opcao == 1:
        adicionar_tarefa()

    #Opção 2 - Listar todas as tarefas:
    elif opcao == 2:
        listar_tarefas()

    #Opção 3 - Remover tarefa pelo nome:
    elif opcao == 3:
        remover_tarefa()

    #Opção 4 - Sair:
    elif opcao == 4:
        print(f"\nObrigado pela sua cooperação!!!")
        print("\tPROGRAMA ENCERRADO.")
        break

    #Opção Inválida:
    else:
        print("Opção inválida, tente novamente.")