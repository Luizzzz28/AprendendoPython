#Listas de Frutas com Py
frutas = ["uva", "pessego", "morango", "amora", "maça", "laranja"]
print(f"Minhas frutas: {frutas}")

print(f"Primeira fruta: {frutas[0]}")
print(f"Última fruta: {frutas[5]}") #ou print(f"Última fruta: {frutas[-1]}")
print(f"\nFrutas 1 a 4: {frutas[0:4]}")

#operações com listas
frutas.append("abacaxi") #adiciona um item no final da lista
print(f"\nFrutas: {frutas}")

ultima = frutas.pop() #remove o último item da lista e retorna ele

print(f"\nFrutas: {frutas}")
print(ultima)

frutas.pop(0) #remove o item do índice 0 (uva)
print(f"\nFrutas: {frutas}")

frutas.insert(0, "limão") #adicionar uma nova fruta no índice 0
print(f"\nFrutas: {frutas}")

#Ordena a lista em ordem crescente (ou alfabética).
frutas.sort()
print(f"\nFrutas: {frutas}")

#Inverte a ordem dos elementos sem ordenar (decrescente).;
frutas.reverse()
print(f"\nFrutas: {frutas}")

#Retorna o tamanho da lista (quantidade de elementos) "(quantas frutas tem na lista)".
print(f"Quantidade de frutas: {len(frutas)}\n")

for fruta in frutas:
    print(fruta)

#Lista Mista
lista_mista = [1, "dois", 3.0, True, [5, 6, 7]]
print(f"\nLista Mista: {lista_mista[1:3]}")
