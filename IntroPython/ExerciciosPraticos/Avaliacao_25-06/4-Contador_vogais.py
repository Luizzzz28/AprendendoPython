'''
4. Contador de vogais (1,11).
Enunciado:
Faça um algoritmo que:
 Solicite uma palavra ao usuário;
 Conte quantas vogais existem na palavra;
 Mostre na tela o total de vogais.
Objetivo: uso de for, controle condicional e contadores
'''

vogais = ["a", "e", "i", "o", "u", "á", "é", "í", "ó", "ú"]
palavra = input("\nDigite uma palavra qualquer: ").lower()
cont_vogais = 0

print(f"\t\nAnálise da palavra: {palavra}")
#Analisar e localizar cada vogal da palavra
for letra in palavra:
    if letra in vogais:
        cont_vogais += 1

print(f"Total de vogais na palavra: {cont_vogais}\n")
