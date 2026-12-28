'''Crie um programa que peça ao usuário o nome de um aluno e
as três notas que ele obteve em uma disciplina, junto com o
peso de cada uma dessas notas (ou seja, a importância de
cada nota na média final). O programa deve calcular a média
ponderada do aluno e exibir o resultado com uma mensagem
personalizada.
'''

#Pedir os Dados do aluno:
nome = input("Digite o nome do aluno(a): ")
nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))

#Calcular média ponderada de um aluno com base em suas notas e pesos:
peso1 = int(input("Digite o peso da primeira nota: "))
peso2 = int(input("Digite o peso da segunda nota: "))
peso3 = int(input("Digite o peso da terceira nota: "))
media_ponderada = (nota1 * peso1 + nota2 * peso2 + nota3 * peso3) / (peso1 + peso2 + peso3)

#Mostrar resultado final:
print(f"\nO aluno(a) {nome} tem uma média ponderada de: {media_ponderada:.2f}")