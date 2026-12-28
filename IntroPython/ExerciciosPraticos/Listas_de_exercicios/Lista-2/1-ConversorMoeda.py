'''
1. Crie um programa em Python que recebe um valor em reais e
o converte para outra moeda. Use um menu para escolher a
moeda de destino:
1. Dólar
2. Euro
3. Libra
4. Iene
O programa deve perguntar o valor em reais e exibir o
valor convertido para a moeda escolhida. Use valores
fictícios para as taxas de conversão:
1 Real = 0.19 Dólar
1 Real = 0.17 Euro
1 Real = 0.15 Libra
1 Real = 25 Ienes
'''

#Informar um valor:
varReais = float(input("Informe o valor em R$ (Reais): "))

#Escolher opção para conversão:
print("\n== POSSÍVEIS CONVERSÕES ==")
print("\t1. Dólar")
print("\t2. Euro")
print("\t3. Libra")
print("\t4. Iene")
opcao = int(input("\nEscolha uma das opções para converter: "))

#Opção 1 - Dólar:
if opcao == 1:
    #Conversão:
    Dolar = varReais * 0.19
    print(f"Valor R${varReais} em dólar: {Dolar:.2f} doláres")
    print("\tPROGRAMA ENCERRADO.\n")

#Opção 2 - Euro:
elif opcao == 2:
    #Conversão:
    Euro = varReais * 0.17
    print(f"Valor R${varReais} em euro: {Euro:.2f} euros")
    print("\tPROGRAMA ENCERRADO.\n")

#Opção 3 - Libra:
elif opcao == 3:
    #Conversão:
    Libra = varReais * 0.15
    print(f"Valor R${varReais} em libra: {Libra:.2f} libras")
    print("\tPROGRAMA ENCERRADO.\n")

#Opção 4 - Iene:
elif opcao == 4:
    #Conversão:
    Iene = varReais * 25
    print(f"Valor R${varReais} em iene: {Iene:.2f} ienes")
    print("\tPROGRAMA ENCERRADO.\n")

#Opção inválida:
else:
    print("Opção Inválida: \n\tOpção não correspondente, tente novamente.")
    print("\tPROGRAMA ENCERRADO.\n")