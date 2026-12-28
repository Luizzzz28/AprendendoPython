#Entrada de dados
nome = input("Digite seu nome: ")
distancia = float(input("Digite a distância a ser percorrida (em km): "))
velocidade = float(input("Digite a velocidade média (em km/h): "))
consumo = float(input("Digite o consumo do veículo (em km/l): "))
preco_combustivel = float(input("Digite o preço do combustível (em R$): "))

#Processamento
tempo = distancia / velocidade
litros = distancia / consumo
custo = litros * preco_combustivel

#Saída de dados
print("\nRELATÓRIO DE VIAGEM")
print(f"Passageiro: {nome}")
print(f"Distância: {distancia:.1f} km")
print(f"Velocidade média: {velocidade:.1f} km/h")
print(f"Tempo de viagem: {tempo:.2f} horas")
print(f"Combustível necessários: {litros:.2f} litros")
print(f"Custo estimado de viagem: R$ {custo:.2f}")