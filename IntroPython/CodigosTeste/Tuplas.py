#Tupla com números
minha_tupla = (1, 2, 3, 4, 5)
print(minha_tupla)

print("primeiro elemento: " + str(minha_tupla[0]))  # Acessando o primeiro elemento
print("\n")

for elemento in minha_tupla:
    print(f"elemento: {elemento}")

#Desempacotamento de tupla
ponto = (3, 4)
x, y = ponto
print(f"\nx: {x}") # 3
print(f"y: {y}\n") # 4

#Lista de tuplas
alunos_notas = [("Ana", 8.5), ("Bruno", 7.0), ("Carla", 9.3)]
for nome, nota in alunos_notas:
    print(f"{nome} tirou nota {nota}")

#Tupla com diferentes tipos de dados
minha_tupla_mista = (1, "Olá", 3.14, [1, 2, 3])
print(f"\nminha_tupla_mista: {minha_tupla_mista}")

#Usar tuplas como chaves em dicionários
coordenadas = {(0, 0): "origem", (1, 2): "ponto A"}
print(coordenadas[(1, 2)]) # ponto A

#Exemplo de uso de tuplas para representar produtos em um estoque
produtos = [(1001, "Caneta", 1.50), (1002, "Caderno", 12.00), (1003, "Mochila", 75.90)]
codigo_busca = 1002

for produto in produtos:
  codigo, nome, preco = produto
  if codigo == codigo_busca:
    print(f"Produto encontrado: {nome} - R$ {preco:.2f}")
    break
  else:
    print("Produto não encontrado.")