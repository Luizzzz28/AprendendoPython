#Repetições com Python --> While() e For()

print("========Repetições com Python --> While() e For()========\n")
print("-----Repetição com While()")
num = int(input("Digite um número: "))
i = 0
while i < num:
    print(str("\t" + str(i + 1)))
    i += 1
print(f"\nSão {i} números de 1 até {num}.\n")

print("-----Repetição com For()")
num = int(input("Digite um número: "))
for i in range(num):
    print(str("\t" + str(i + 1)))
    
print(f"\nSão {num} números de 1 até {num}.")
print()

#Com listas + For(): --- função in()

print("-----Repetição com For() + Listas\n")
time = ["Taffarel", "Aldair", "Marcio Santos", "Romario"]
print("Jogadores do time:")
for jogador in time:
    print(str("\t" + jogador))

#Função range()

#Ex.1: Números de 0 até determinada quantidade de números que você deseja imprimir.

num = int(input("Digite um número: "))
for i in range(num):
    print(i)  # Saída: Isso imprimirá os números de 0 a determinada quantidade.
print(f"\nSão {i + 1} números de 0 até {i}.\n")

#Ex.2: Números de 1 até determinada quantidade de números que você deseja imprimir.

num = int(input("Digite um número: "))
for i in range(1, num):
    print(i)
print(f"\nSão {i} números de 1 a {i}")


#Função enumerate() --- Númera os itens em uma lista, tupla ou etc
nomes = ["Goku", "Vegeta", "Gohan"]
print("Personagens de Dragon Ball:")
for i, nome in enumerate(nomes):
    print(f"\t{i}: {nome}")
    '''
        Saída:
        0. Goku
        1. Vegeta
        2. Gohan
    '''
print()
#Atributo -- enumerate() + start = (valor de início)
#Arsenal de Armas:
armas = ["faca", "pistola", "rifle", "granada", "escopeta"]
print("Meu arsenal:")
for i, arma in enumerate(armas, start = 1):
    print(f"\t{i}: {arma}")
    '''
    Saída:
    1. faca
    2. pistola
    3. rifle
    4. granada
    5. escopeta
    '''
print()

#Lista de 5 Frutas adicionada pelo Usuário
frutas = [ ]
for i in range(5):
    fruta = input(f"Digite o nome da fruta {i+1}: ")
    frutas.append(fruta)
    
print("\nLista de frutas:")
for indice, fruta in enumerate(frutas, start=1):
   print(f"{indice}. {fruta}")

print()

#Contador de Vogais
vogais = "aeiou"
contador_vogais = 0

palavra = input("Digite uma palavra: ").lower()
print(f"\nAnalisando a palavra: {palavra}\n")
for i in range(len(palavra)):
    letra = palavra[i]
if letra in vogais:
   contador_vogais += 1
   print(f"Vogal '{letra}' encontrada na posição {i}")
print(f"\nTotal de vogais na palavra: {contador_vogais}")

#Funções de Modificação do controle do fluxo ---> Break(), Pass(), Continue()

#Uso do break()
print("==Uso do break()==")
for i in range(10):
    if i == 7:
        break #Para e sai do loop quando chega no 7
    print("\t",i)
print()

#Uso do continue()
print("==Uso do continue()==")
for i in range(7):
    if i == 5:
        continue #Ignora o número 5
    print("\t",i)
print()

#Uso do pass()
def funcao_futura():
    pass #Implantação de uma futura função aqui

#Acesso a uma conta com senha
senha_correta = "python123"
tentativas = 0

print("=== Bem-vindo ao sistema ===")

while True:
 senha = input("Digite a senha: ")
 if senha == "":
     print("Senha vazia! Tente novamente.\n")
     continue
 tentativas += 1
 if senha == senha_correta:
     print("Acesso permitido!")
     break
 print("Senha incorreta.\n")
 if tentativas >= 3:
     print("Número de tentativas excedido. Acesso bloqueado.")
     break