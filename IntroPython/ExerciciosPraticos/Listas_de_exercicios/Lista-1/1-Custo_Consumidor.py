'''O custo ao consumidor de um carro novo é a soma do custo
de fábrica com a porcentagem do distribuidor e dos impostos
(aplicados ao custo de fábrica). Supondo que a porcentagem
do distribuidor seja de 12% do preço de fábrica e os impostos
de 30% do preço de fábrica, fazer um programa em Python
para ler o custo de fábrica de um carro e imprimir o custo ao
consumidor.'''

#Inserir o custo de fábrica:
custo_fabrica = float(input("\nDigite o custo de fábrica do carro: R$ "))

#Calcular o valor do distribuidor e dos impostos:
distribuidor = custo_fabrica * 0.12 #porcentagem: 12%
impostos = custo_fabrica * 0.30 #porcentagem: 30%

#Somar tudo e obter o custo final:
custo_final = custo_fabrica + distribuidor + impostos
print(f"\tO custo final ao consumidor será de R$ {custo_final}.")