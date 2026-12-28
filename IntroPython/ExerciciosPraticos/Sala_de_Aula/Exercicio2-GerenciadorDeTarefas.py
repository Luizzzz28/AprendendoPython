'''
● Você vai criar um programa que gerencia uma lista de tarefas. O
programa deve:
1. Permitir que o usuário adicione tarefas. Cada tarefa deve ter:
Descrição (string), Prioridade (inteiro de 1 a 5, onde 1 é a prioridade
mais alta) e Status (inicialmente “pendente”);

2. Armazenar cada tarefa como um dicionário com as chaves
"descrição", "prioridade" e "status";

3. Manter todas as tarefas numa lista;

4. Criar funções para: Adicionar tarefas, Mostrar todas as tarefas
ordenadas por prioridade (da maior para a menor) e Marcar uma
tarefa como concluída (alterar o status para “concluída”);

5. Criar uma função main() que permita ao usuário escolher opções
num menu para: Adicionar tarefa, Listar tarefas, Marcar tarefa como
concluída e Sair do programa.
'''

# ============================================================
# GERENCIADOR DE TAREFAS
# ============================================================
# Este programa foi criado para gerenciar uma lista de tarefas.
#
# Ele permite:
# 1. Adicionar uma tarefa;
# 2. Listar as tarefas por prioridade;
# 3. Marcar uma tarefa como concluída;
# 4. Sair do programa.
#
# O programa usa três conceitos principais:
#
# LISTA:
# A lista será usada para guardar todas as tarefas cadastradas.
#
# DICIONÁRIO:
# Cada tarefa será representada por um dicionário.
# O dicionário terá três informações:
# "descrição", "prioridade" e "status".
#
# FUNÇÕES:
# As funções serão usadas para organizar o código.
# Cada função terá uma responsabilidade específica.
# ============================================================

# ============================================================
# LISTA PRINCIPAL DO PROGRAMA
# ============================================================
# Aqui criamos uma lista vazia chamada "tarefas".
#
# Ela começa vazia porque, no início do programa,
# nenhuma tarefa foi cadastrada ainda.
#
# Sempre que o usuário adicionar uma nova tarefa,
# essa tarefa será colocada dentro dessa lista.
tarefas = []

# ============================================================
# FUNÇÃO PARA ADICIONAR TAREFA
# ============================================================
def adicionar_tarefa():

    # Esta função serve para cadastrar uma nova tarefa.

    # O comando input() pede uma informação ao usuário.
    # Aqui, o usuário deve digitar a descrição da tarefa.
    #
    # Exemplo de descrição:
    # "Estudar Python"
    # "Fazer atividade"
    # "Ler o material da aula"
    descricao = input("Digite a descrição da tarefa: ")

    # Aqui o programa pede a prioridade da tarefa.
    #
    # A prioridade deve ser um número inteiro de 1 a 5.
    # O número 1 representa a prioridade mais alta.
    # O número 5 representa a prioridade mais baixa.
    #
    # Como o input() recebe o valor como texto,
    # usamos int() para transformar esse valor em número inteiro.
    prioridade = int(input("Digite a prioridade da tarefa, de 1 a 5: "))

    # Este if verifica se a prioridade informada está correta.
    #
    # A prioridade só será aceita se for maior ou igual a 1
    # e menor ou igual a 5.
    if prioridade >= 1 and prioridade <= 5:

        # Aqui criamos um dicionário chamado "tarefa".
        #
        # Um dicionário guarda informações no formato chave e valor.
        #
        # Neste caso:
        # A chave "descrição" guarda a descrição digitada pelo usuário.
        # A chave "prioridade" guarda a prioridade digitada pelo usuário.
        # A chave "status" guarda a situação da tarefa.
        #
        # Toda tarefa começa com o status "pendente".
        tarefa = {
            "descrição": descricao,
            "prioridade": prioridade,
            "status": "pendente"
        }

        # O método append() adiciona um novo item ao final da lista.
        #
        # Aqui estamos adicionando o dicionário "tarefa"
        # dentro da lista "tarefas".
        tarefas.append(tarefa)

        # Mensagem exibida quando a tarefa é cadastrada corretamente.
        print("Tarefa adicionada com sucesso.")

    else:

        # Este else será executado se o usuário digitar
        # uma prioridade fora do intervalo permitido.
        #
        # Exemplo:
        # 0, 6, 10 ou qualquer número que não esteja entre 1 e 5.
        print("Prioridade inválida. A tarefa não foi cadastrada.")

# ============================================================
# FUNÇÃO PARA LISTAR TAREFAS
# ============================================================
def listar_tarefas():

    # Esta função mostra todas as tarefas cadastradas,
    # organizadas pela prioridade.

    # A função len() mostra quantos itens existem na lista.
    #
    # Se len(tarefas) for igual a 0,
    # significa que a lista está vazia.
    if len(tarefas) == 0:

        # Mensagem exibida quando não há nenhuma tarefa cadastrada.
        print("Nenhuma tarefa cadastrada.")

    else:

        # Esta mensagem será exibida se existirem tarefas na lista.
        print("\nLISTA DE TAREFAS ORDENADAS POR PRIORIDADE")

        # Como a prioridade 1 é a mais alta,
        # mostramos primeiro as tarefas de prioridade 1.
        print("\nPrioridade 1:")

        # O for percorre todos os itens da lista "tarefas".
        #
        # Cada item da lista é um dicionário.
        # Durante a repetição, cada dicionário será chamado de "tarefa".
        for tarefa in tarefas:

            # Aqui verificamos se a prioridade da tarefa é igual a 1.
            if tarefa["prioridade"] == 1:

                # Se a prioridade for 1, mostramos os dados da tarefa.
                print("Descrição:", tarefa["descrição"])
                print("Status:", tarefa["status"])
                print()

        # Agora mostramos as tarefas de prioridade 2.
        print("\nPrioridade 2:")

        for tarefa in tarefas:

            # Verifica se a prioridade da tarefa é igual a 2.
            if tarefa["prioridade"] == 2:

                print("Descrição:", tarefa["descrição"])
                print("Status:", tarefa["status"])
                print()

        # Agora mostramos as tarefas de prioridade 3.
        print("\nPrioridade 3:")

        for tarefa in tarefas:

            # Verifica se a prioridade da tarefa é igual a 3.
            if tarefa["prioridade"] == 3:

                print("Descrição:", tarefa["descrição"])
                print("Status:", tarefa["status"])
                print()

        # Agora mostramos as tarefas de prioridade 4.
        print("\nPrioridade 4:")

        #serve para “olhar” uma tarefa de cada vez dentro da lista.
        # Isso está relacionado ao uso de listas e dicionários,
        # em que listas armazenam vários elementos e dicionários organizam informações por chaves e valores
        for tarefa in tarefas:

            # Verifica se a prioridade da tarefa é igual a 4.
            if tarefa["prioridade"] == 4:

                print("Descrição:", tarefa["descrição"])
                print("Status:", tarefa["status"])
                print()

        # Por fim, mostramos as tarefas de prioridade 5.
        print("\nPrioridade 5:")

        for tarefa in tarefas:

            # Verifica se a prioridade da tarefa é igual a 5.
            if tarefa["prioridade"] == 5:

                print("Descrição:", tarefa["descrição"])
                print("Status:", tarefa["status"])
                print()

# ============================================================
# FUNÇÃO PARA MARCAR TAREFA COMO CONCLUÍDA
# ============================================================
def marcar_tarefa_concluida():

    # Esta função altera o status de uma tarefa.
    #
    # A tarefa começa com o status "pendente".
    # Quando for concluída, o status será alterado para "concluída".

    # Primeiro, verificamos se existem tarefas cadastradas.
    if len(tarefas) == 0:

        # Se a lista estiver vazia, não há tarefa para concluir.
        print("Nenhuma tarefa cadastrada.")

    else:

        # Se houver tarefas cadastradas, mostramos todas elas.
        print("\nTAREFAS CADASTRADAS")

        # O for percorre todas as tarefas da lista.
        for tarefa in tarefas:

            # Mostra a descrição e o status de cada tarefa.
            print("Descrição:", tarefa["descrição"])
            print("Status:", tarefa["status"])
            print()

        # Como não estamos usando número de posição,
        # o usuário deverá digitar a descrição da tarefa
        # que deseja marcar como concluída.
        descricao_busca = input("Digite a descrição da tarefa que deseja concluir: ")

        # Esta variável será usada para controlar
        # se a tarefa foi encontrada ou não.
        #
        # Ela começa com o valor "não",
        # porque ainda não encontramos a tarefa.
        encontrada = "não"

        # O for percorre todas as tarefas da lista.
        for tarefa in tarefas:

            # Aqui comparamos a descrição digitada pelo usuário
            # com a descrição da tarefa atual.
            if tarefa["descrição"] == descricao_busca:

                # Se as descrições forem iguais,
                # o status da tarefa será alterado para "concluída".
                tarefa["status"] = "concluída"

                # Como a tarefa foi encontrada,
                # alteramos a variável "encontrada" para "sim".
                encontrada = "sim"

                # Mensagem confirmando a alteração.
                print("Tarefa marcada como concluída.")

        # Depois de procurar em todas as tarefas,
        # verificamos se a variável "encontrada" continua como "não".
        #
        # Se continuar como "não",
        # significa que nenhuma tarefa tinha a descrição digitada.
        if encontrada == "não":

            print("Tarefa não encontrada.")


# ============================================================
# FUNÇÃO PRINCIPAL DO PROGRAMA
# ============================================================
def main():

    # Esta é a função principal.
    #
    # Ela mostra o menu e chama a função correspondente
    # à opção escolhida pelo usuário.

    print("\n===== GERENCIADOR DE TAREFAS =====")
    print("1. Adicionar tarefa")
    print("2. Listar tarefas")
    print("3. Marcar tarefa como concluída")
    print("4. Sair")

    # O usuário escolhe uma opção do menu.
    opcao = input("Escolha uma opção: ")

    # Se o usuário digitar "1",
    # a função adicionar_tarefa() será chamada.
    if opcao == "1":

        adicionar_tarefa()

    else:

        # Se a opção não for "1",
        # o programa verifica se é "2".
        if opcao == "2":

            listar_tarefas()

        else:

            # Se a opção não for "2",
            # o programa verifica se é "3".
            if opcao == "3":

                marcar_tarefa_concluida()

            else:

                # Se a opção não for "3",
                # o programa verifica se é "4".
                if opcao == "4":

                    print("Programa encerrado.")

                else:

                    # Se não for nenhuma das opções anteriores,
                    # o programa informa que a opção é inválida.
                    print("Opção inválida.")

# ============================================================
# INÍCIO DA EXECUÇÃO DO PROGRAMA
# ============================================================
# Esta linha chama a função main().
#
# Isso significa que o programa começa a funcionar a partir daqui.
main()