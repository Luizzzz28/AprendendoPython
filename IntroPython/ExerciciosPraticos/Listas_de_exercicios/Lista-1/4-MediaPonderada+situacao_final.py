'''Elabore um programa em Python que leia as duas notas de
prova (P1 e P2) e duas notas de trabalho (T1 e T2) e
posteriormente exiba a mensagem ‘Aprovado’ ou ‘Não
aprovado’ dependendo dos valores obtidos, conforme as
regras de cálculo definidas a seguir:
• Média de provas: MP = (P1 + P2)/2
• Média de trabalhos: MT = (T1 + T2)/2
• Média final: MF = 0,8MP + 0,2MT
• Situação:
◦ Se MF ≥ 6,0 → aprovado
◦ Se MF < 6,0 → não aprovado
'''

#Insere e Leitura das notas:
P1 = float(input("Digite a nota da 1° prova: "))
P2 = float(input("Digite a nota da 2° prova: "))
T1 = float(input("\nDigite a nota da 1° trabalho: "))
T2 = float(input("Digite a nota da 2° trabalho: "))

#Calculo das notas:
MP = (P1 + P2) / 2
MT = (T1 + T2) / 2
MF = 0.8 * MP + 0.2 * MT

#Apresentar as médias finais:
print(f"\nMédias finais de cada processo de avaliação:")
print(f"\tMédia de provas (MP): {MP:.2f}")
print(f"\tMédia de trabalhos (MT): {MT:.2f}")
print(f"\tMédia final (MF): {MF:.2f}")

#Verificação da situação:
print("\nSituação final:")
if MF >= 6.0:
    print("\tAprovado")
else:
    print("\tReprovado")