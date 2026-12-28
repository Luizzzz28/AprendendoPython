'''Faça um programa em Python que leia dois números inteiros
quaisquer para as variáveis A e B, efetue a troca dos valores
de forma que A passe a armazenar o valor de B e que B
passe armazenar o valor de A e que imprima os valores
trocados.'''

#Insere dos números para A e B:
A = int(input("Digite o 1° número: "))
B = int(input("Digite o 2° número: "))

#Apresentação em ordem original ---> A-B:
print(f"\n\tValores de A e B em ordem original ('A-B'): ")
print(f"A = {A}")
print(f"B = {B}")

#Troca dos valores de A-B para B-A:
A, B = B, A

print(f"\tValores depois da troca: ")
print(f"A = {A}")
print(f"B = {B}")