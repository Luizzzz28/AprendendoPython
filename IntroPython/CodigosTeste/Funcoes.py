#Funções em Python
def minha_funcao():
    print("Olá, esta é a minha função simples!\n")
minha_funcao()

#Função com parâmetros
def saudacao(nome):
    print(f"Olá, {nome}! Bem-vindo(a)!")
    
saudacao("Alice")
saudacao("Bob")
saudacao("Charlie")
print()

#Funções com retorno:

#soma de dois números
def soma(a, b):
    return a + b

resultado = soma(5, 3)
print(f"A soma de 5 e 3 é: {resultado}\n") # --> soma = 8

#saudação
def saudacao(nome):
    return f"Olá, {nome}!"

mensagem = saudacao("Alice")
print(mensagem) # --> Olá, Alice!
print()

#para criar uma pessoa com base em um dicionário
def criar_pessoa(nome, idade):
    pessoa = {"Nome": nome, "Idade": idade, "Maior_de_idade": idade >= 18}
    return pessoa

dados = criar_pessoa("Alice", 30)
dados_outro = criar_pessoa("Fábio", 3)

print("Dados da pessoa: " + str(dados) + str("\n")) # --> {'Nome': 'Alice', 'Idade': 30, 'Maior_de_idade': True}
print("Dados da outra pessoa: " + str(dados_outro) + str("\n")) # --> {'Nome': 'Fábio', 'Idade': 3, 'Maior_de_idade': False}

#com coordenadas:
def coordenadas():
    latitude = -23.5505
    longitude = -46.6333
    return latitude, longitude

local = coordenadas()
print(f"Coordenadas: {local}") # --> (-23.5505, -46.6333)

#Função usando comando main():
'''É comum usá-la para organizar o código, especialmente em programas maiores.
pode definir uma função chamada main() e chamá-la usando o seguinte padrão:'''

def main():
   print("\nEste é o início do programa.")
# Isso garante que o main só será executado se o script for rodado diretamente
if __name__ == "__main__":
 main()
