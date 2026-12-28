'''
3. Faça um programa em Python que leia dois valores inteiros, x
e y. Por meio de multiplicações sucessivas, calcule e exiba a
função de exponenciação xy
(Obs: quando o valor de y for 0,
não importa o valor de x, o resultado sempre será 1.)
Utilizar função.
'''
#Função exponencial para x e y:
def exponenciar():
    expo = x ** y
    print(f"\nO valor de {x} elevado a {y} é igual a: {expo}")

#Informar valores x e y:
x = int(input("Informe um valor inteiro para x: "))
y = int(input("Informe um valor inteiro para y: "))

#Chamar função exponenciar():
exponenciar()
print("\tFIM DO PROGRAMA\n")