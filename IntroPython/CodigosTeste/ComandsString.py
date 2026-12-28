#Comandos úteis para String:

#Concatenar strings:
print("Olá " + "carinha!!")

#Tamanho de uma string - len()
print("O tamanho da string 'Olá carinha!!' é de " + str(len("Olá carinha!! ")) + " caracteres")

#para verificar se uma frase ou caractere está presente em uma string - in():
print("carinha" in "Olá carinha!!")  # Isso retornará True, pois "carinha" está presente na string.
print("mundo" in "Olá carinha!!")  # Isso retornará False, pois "mundo" não está presente na string.

#string formatado - f-string:
nome = "Luiz Felipe"
idade = 18

print(f"\n{nome} tem {idade} anos.")  # Isso imprimirá: Luiz Felipe tem 18 anos.

#em casas decimais - :.2f
preco = 19.99
quantidade = 3

print(f"\nTotal: R$ {preco * quantidade:.2f}")  # Isso imprimirá: Preço total: R$ 59.97

