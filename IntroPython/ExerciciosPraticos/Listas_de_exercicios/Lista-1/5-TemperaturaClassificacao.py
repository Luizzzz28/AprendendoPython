'''Faça um programa em Python que leia a temperatura em
graus Celsius e determine a classificação da temperatura:
• Menor que 0°C: Frio extremo
• De 0°C a 10°C: Frio
• De 11°C a 25°C: Ameno
• De 26°C a 35°C: Quente
• Maior que 35°C: Muito quente
'''

#Informar temperatura em °C:
temperatura = float(input("Informe a Temperatura em °C: "))

#Classificação temperatura:
if temperatura < 0:
    classificacao = "Frio extremo"
elif 0 <= temperatura <= 10:
    classificacao = "Frio"
elif 11 <= temperatura <= 25:
    classificacao = "Ameno"
elif 26 <= temperatura <= 35:
    classificacao = "Quente"
else:  # temperatura > 35
    classificacao = "Muito quente"

#Exibição do resultado
print(f"\nTemperatura: {temperatura:.1f}°C")
print(f"Classificação: {classificacao}")