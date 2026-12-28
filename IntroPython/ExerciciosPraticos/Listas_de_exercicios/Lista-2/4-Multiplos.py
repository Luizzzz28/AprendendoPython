'''
4. Faça um programa em Python que imprima todos múltiplos de
x, entre 1 e 100, onde x é um número informado pelo usuário.
Utilizar função
'''

#Função para fazer múltiplos:
def fazer_multiplos():
    for x_multi in range(x, 101, x): #Vai aumentar de x em x até ou aproximado de 100.
        print("\t", x_multi)

#Informar valor de x:
x = int(input("Informe o valor de x: "))
print(f"\nMúltiplos de {x} até ou aproximado de 100:")

fazer_multiplos()