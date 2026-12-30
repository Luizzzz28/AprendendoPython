'''
8. Uma universidade está organizando os dados de participação
dos alunos em dois eventos acadêmicos: uma palestra sobre
Inteligência Artificial e um workshop de Programação em
Python. 
Os dados de presença são armazenados em dois
conjuntos distintos: palestra_ia e workshop_python, contendo
os nomes dos alunos que participaram de cada evento.
Escreva um programa em Python com o seguinte menu interativo:

1. Adicionar aluno a um evento: O programa deve perguntar
o nome do aluno e em qual evento ele participou (IA ou
Python) e adicionar o nome ao conjunto correspondente.

2. Mostrar alunos que participaram de ambos os eventos:
Exiba os nomes que aparecem nos dois conjuntos
(interseção).

3. Mostrar alunos que participaram somente da palestra de
IA: Exiba os nomes que estão no conjunto da palestra, mas
não no workshop (diferença).

4. Mostrar alunos que participaram de pelo menos um evento:
Exiba a união dos dois conjuntos, sem repetições.

5. Verificar participação de um aluno: Solicite o nome de um
aluno e diga se ele participou de ambos, somente um ou
nenhum dos eventos.

6. Sair

O programa deve funcionar em laço até que o usuário
escolha a opção de sair. Utilize operações com conjuntos
(union, intersection, difference) para resolver as tarefas.
Utilizar função.
'''

# Funções a utilizar

# 1. Adicionar aluno a um evento
def adicionar_aluno(palestra_ia, workshop_python):
    print("\n\t!!! ADICIONAR ALUNO(a) !!!")
    # Informar nome e evento que o aluno participou
    nome = input("\nDigite o nome do aluno(a): ") .strip().lower()
    evento = input("Digite o evento (IA ou Python): ").strip().lower()

    # Adicionar o aluno ao conjunto correspondente
    if evento == "ia":
        palestra_ia.add(nome)
        print(f"\nAluno(a) {nome} adicionado à palestra de IA.")
    elif evento == "python":
        workshop_python.add(nome)
        print(f"\nAluno(a) {nome} adicionado ao workshop de Python.")
    else:
        print("\nEvento inválido. Por favor, escolha 'IA' ou 'Python'.")

    print("\n\t!!! OPERAÇÃO ENCERRADA !!!")

# 2. Mostrar alunos que participaram de ambos os eventos
def mostrar_alunos_ambos_eventos(palestra_ia, workshop_python):
    print("\n\t!!! ALUNOS(as) QUE PARTICIPARAM DE AMBOS OS EVENTOS !!!")
    alunos_ambos = palestra_ia.intersection(workshop_python)
    if alunos_ambos:
        print("\nAlunos(as) que participaram de ambos os eventos:")
        for aluno in alunos_ambos:
            print("\t• ", aluno)
    else:
        print("\nNenhum aluno(a) participou de ambos os eventos.")

    print("\n\t!!! OPERAÇÃO ENCERRADA !!!")

# 3. Mostrar alunos que participaram somente da palestra de IA
def mostrar_alunos_somente_ia(palestra_ia, workshop_python):
    print("\n\t!!! ALUNOS(as) QUE PARTICIPARAM SOMENTE DA PALESTRA DE IA !!!")
    alunos_somente_ia = palestra_ia.difference(workshop_python)
    if alunos_somente_ia:
        print("\nAlunos(as) que participaram somente da palestra de IA:")
        for aluno in alunos_somente_ia:
            print("\t• ", aluno)
    else:
        print("\nNenhum aluno(a) participou somente da palestra de IA.")

    print("\n\t!!! OPERAÇÃO ENCERRADA !!!")

# 4. Mostrar alunos que participaram de pelo menos um evento
def mostrar_alunos_pelo_menos_um_evento(palestra_ia, workshop_python):
    print("\n\t!!! ALUNOS(as) QUE PARTICIPARAM DE PELO MENOS UM EVENTO !!!")
    alunos_pelo_menos_um = palestra_ia.union(workshop_python)
    if alunos_pelo_menos_um:
        print("\nAlunos(as) que participaram de pelo menos um evento:")
        for aluno in alunos_pelo_menos_um:
            print("\t• ", aluno)
    else:
        print("\nNenhum aluno(a) participou de nenhum evento.")

    print("\n\t!!! OPERAÇÃO ENCERRADA !!!")

# 5. Verificar participação de um aluno
def verificar_participacao_aluno(palestra_ia, workshop_python):
    print("\n\t!!! VERIFICAR PARTICIPAÇÃO DE UM ALUNO(a) !!!")
    # Verificar se existe um aluno(a) cadastrado
    if not palestra_ia and not workshop_python:
        print("\nNão há nenhum registro de aluno(a) cadastrado(a).")
        return
    
    # Solicitar o nome do aluno
    nome = input("\nDigite o nome do aluno(a): ") .strip().lower()

    if nome in palestra_ia and nome in workshop_python:
        print(f"\nO(a) aluno(a) {nome} participou de ambos os eventos.")
    elif nome in palestra_ia:
        print(f"\nO(a) aluno(a) {nome} participou somente da palestra de IA.")
    elif nome in workshop_python:
        print(f"\nO(a) aluno(a) {nome} participou somente do workshop de Python.")
    else:
        print(f"\nO(a) aluno(a) {nome} não participou de nenhum evento.")

    print("\n\t!!! OPERAÇÃO ENCERRADA !!!")

# Menu principal
def menu():
    palestra_ia = set()
    workshop_python = set()

    while True:
        print("\n--- POSSÍVEIS OPÇÕES ---")
        print("\t1. Adicionar aluno(a) a um evento")
        print("\t2. Mostrar alunos(as) que participaram de ambos os eventos")
        print("\t3. Mostrar alunos(as) que participaram somente da palestra de IA")
        print("\t4. Mostrar alunos(as) que participaram de pelo menos um evento")
        print("\t5. Verificar participação de um aluno(a)")
        print("\t6. Sair")

        opcao = input("\nEscolha uma opção de acordo com o menu: ")

        # Opção 1. Adicionar aluno a um evento
        if opcao == "1":
            adicionar_aluno(palestra_ia, workshop_python)

        # Opção 2. Mostrar alunos que participaram de ambos os eventos
        elif opcao == "2":
            mostrar_alunos_ambos_eventos(palestra_ia, workshop_python)

        # Opção 3. Mostrar alunos que participaram somente da palestra de IA
        elif opcao == "3":
            mostrar_alunos_somente_ia(palestra_ia, workshop_python)

        # Opção 4. Mostrar alunos que participaram de pelo menos um evento
        elif opcao == "4":
            mostrar_alunos_pelo_menos_um_evento(palestra_ia, workshop_python)

        # Opção 5. Verificar participação de um aluno
        elif opcao == "5":
            verificar_participacao_aluno(palestra_ia, workshop_python)

        # Opção 6. Sair
        elif opcao == "6":
            print("\n\t!!!FINALIZANDO PROGRAMA !!!")
            print("Obrigado por utilizar o programa. Até logo!\n")
            break
        else:
            print("\nOpção inválida. Por favor, escolha uma opção válida do menu.")

# Executar o programa
if __name__ == "__main__":
    menu()
