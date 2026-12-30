'''
7. Uma escola aplicou provas em várias turmas e deseja
registrar as maiores notas obtidas por seus alunos. Cada
nota é representada por uma tupla no formato:
(nome_do_aluno, nota, disciplina). Escreva um programa
com o seguinte menu interativo:

1. Adicionar nota: o usuário deve informar o nome do aluno,
a nota (float) e a disciplina, e esses dados devem ser
adicionados como uma nova tupla à lista.

2. Mostrar melhor aluno por disciplina: para cada disciplina
presente na lista, exiba o nome do aluno com a maior nota.

3. Consultar notas por aluno: o usuário digita o nome de um
aluno e o programa mostra todas as notas dele, com a
respectiva disciplina.

4. Exibir notas ordenadas (decrescente): mostre todas as
tuplas da lista ordenadas da maior para a menor nota, no
formato (nota, nome_do_aluno, disciplina).

5. Sair

O programa deve funcionar em laço até que o usuário
escolha a opção de sair. Use tuplas para armazenar as notas
e manipule-as sem alterar sua estrutura original. 
Utilizar função.
'''

# Funções a utilizar:

# 1. Adicionar nota
def adicionar_nota(lista_notas):
    print("\n\t!!! ADICIONAR NOTA !!!")
    # Informar o nome do aluno, nota e disciplina para adição
    nome_aluno = input("\nDigite o nome do aluno(a): ") .strip() .lower()
    nota = float(input("Digite a nota do aluno(a): "))
    disciplina = input("Digite a disciplina: ")  .strip() .lower()
    
    lista_notas.append((nome_aluno, nota, disciplina))
    print("\nNota adicionada com sucesso!!!")

    print("\n\tOPERAÇÃO ENCERRADA !!!")

# 2. Mostrar melhor aluno por disciplina
def mostrar_melhor_aluno(lista_notas):
    print("\n\t!!! MELHOR ALUNO(a) POR DISCIPLINA !!!")
    # Verificar se a lista de notas está vazia
    if not lista_notas:
        print("\nNenhuma nota registrada.")
        print("Adicione notas antes de consultar o melhor aluno(a) por disciplina.")
        print("\n\tOPERAÇÃO ENCERRADA !!!")
        return

    # Criar um dicionário para armazenar a melhor nota por disciplina
    notas_por_disciplina = {}
    for nome_aluno, nota, disciplina in lista_notas:
        if disciplina not in notas_por_disciplina or nota > notas_por_disciplina[disciplina][1]:
            notas_por_disciplina[disciplina] = (nome_aluno, nota)
    for disciplina, (nome_aluno, nota) in notas_por_disciplina.items():
        print(f"Disciplina: {disciplina} | Aluno(a): {nome_aluno} | Maior nota: {nota}")

    print("\n\tOPERAÇÃO ENCERRADA !!!")

# 3. Consultar notas por aluno
def consultar_notas_por_aluno(lista_notas):
    print("\n\t!!! CONSULTAR NOTAS POR ALUNO(a) !!!")

    # Verificar se a lista de notas está vazia
    if not lista_notas:
        print("\nNenhuma nota registrada.")
        print("Adicione notas antes de consultar as notas por aluno(a).")
        print("\n\tOPERAÇÃO ENCERRADA !!!")
        return

    # Informar o nome do aluno para consulta
    nome_aluno = input("\nDigite o nome do aluno(a) para consultar suas notas: ") .strip() .lower()
    notas_aluno = [(nota, disciplina) for aluno, nota, disciplina in lista_notas if aluno == nome_aluno]
    if notas_aluno:
        print(f"\nNotas do aluno(a) {nome_aluno}:")
        for nota, disciplina in notas_aluno:
            print(f"\tDisciplina: {disciplina} | Nota: {nota}")
    else:
        print(f"Nenhuma nota encontrada para o aluno(a) {nome_aluno}.")

    print("\n\tOPERAÇÃO ENCERRADA !!!")

# 4. Exibir notas ordenadas (decrescente)
def exibir_notas_ordenadas(lista_notas):
    print("\n\t!!! EXIBIR NOTAS ORDENADAS (DECRESCENTE) !!!")
    # Verificar se a lista de notas está vazia
    if not lista_notas:
        print("\nNenhuma nota registrada.")
        print("Adicione notas antes de exibir as notas ordenadas.")
        print("\n\tOPERAÇÃO ENCERRADA !!!")
        return

    notas_ordenadas = sorted(lista_notas, key=lambda x: x[1], reverse=True)
    print("\nNotas ordenadas (decrescente):")
    for nome_aluno, nota, disciplina in notas_ordenadas:
        print(f"\tNota: {nota} | Aluno(a): {nome_aluno} | Disciplina: {disciplina}")

    print("\n\tOPERAÇÃO ENCERRADA !!!")


# Função principal para o menu interativo
def menu():
    lista_notas = []
    while True:
        print("\n=== MENU INTERATIVO ===")
        print("\t1. Adicionar nota")
        print("\t2. Mostrar melhor aluno(a) por disciplina")
        print("\t3. Consultar notas por aluno(a)")
        print("\t4. Exibir notas ordenadas (decrescente)")
        print("\t5. Sair")
        opcao = input("\nEscolha uma opção: ")
    
        # Opção 1: Adicionar nota
        if opcao == '1':
            adicionar_nota(lista_notas)

        # Opção 2: Mostrar melhor aluno por disciplina
        elif opcao == '2':
            mostrar_melhor_aluno(lista_notas)

        # Opção 3: Consultar notas por aluno
        elif opcao == '3':
            consultar_notas_por_aluno(lista_notas)

        # Opção 4: Exibir notas ordenadas (decrescente)
        elif opcao == '4':
            exibir_notas_ordenadas(lista_notas)

        # Opção 5: Sair
        elif opcao == '5':
            print("\n\t!!! SAINDO DO PROGRAMA !!!")
            print("\nObrigado por utilizar o sistema de registro de notas!\n")
            break

        # Opção inválida
        else:
            print("\n\t!!! OPÇÃO INVÁLIDA !!!")
            print("\nEsta opção não está disponível. Informe corretamente e Tente novamente.")

# Executar o menu
if __name__ == "__main__":
    menu()
