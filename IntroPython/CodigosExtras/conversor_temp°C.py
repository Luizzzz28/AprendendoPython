'''
Realiza um programa que pede para o usuário escolher uma das opções de conversão de temperatura com base
no seguinte menu:

    == POSSÍVEIS CONVERSÕES ==
    1. Celsius para Fahrenheit
    2. Celsius para Kelvin
    3. Sair

Após escolha, o usuário deve informar a temperatura em °C, e o programa realiza a conversão 
para a unidade escolhida.

Após escolha, calculo, processamento e conversão dos dados obtidos, exiba o resultado da 
conversão na tela.

O programa deve estar em loop e só encerra quando o usuário 
escolher a opção de Sair (opção 3) no menu.
Utilizar funções.
'''

#Funções a utilizar:

    #Fazer conversão de Celsius para Fahrenheit (opção 1):
def celsius_para_fahrenheit():
    try:
        print("\n\t== CONVERSÃO CELSIUS PARA FAHRENHEIT ==")
        temp_celsius = float(input("\nInforme a temperatura em °C: "))

        #Verficar se a temperatura está abaixo do zero absoluto (-273,15°C):
        if temp_celsius < -273.15:
            print(f"\nA temperatura de {temp_celsius:.2f}°C está abaixo do zero absoluto.")
            print("Conversão fisíca inválida. Informe um valor acima de -273,15°C e tente novamente.")
            print("\tOPERAÇÃO ENCERRADA.")
            return None, None

        else:
            #Conversão de Celsius para Fahrenheit:
            temp_fahrenheit = (temp_celsius * 9/5) + 32
            return temp_celsius, temp_fahrenheit
    
    except ValueError:
        print("\nValor inválido. Informe um número e tente novamente.")
        print("\tOPERAÇÃO ENCERRADA.")
        return None, None


    #Fazer conversão de Celsius para Kelvin (opção 2):
def celsius_para_kelvin():
    try:
        print("\n\t== CONVERSÃO CELSIUS PARA KELVIN ==")
        temp_celsius = float(input("\nInforme a temperatura em °C: "))

        #Verficar se a temperatura está abaixo do zero absoluto (-273,15°C):
        if temp_celsius < -273.15:
            print(f"\nA temperatura de {temp_celsius:.2f}°C está abaixo do zero absoluto.")
            print("Conversão fisíca inválida. Informe um valor acima de -273,15°C e tente novamente.")
            print("\tOPERAÇÃO ENCERRADA.")
            return None, None

        else:
            #Conversão de Celsius para Kelvin:
            temp_kelvin = temp_celsius + 273.15
            return temp_celsius, temp_kelvin
    
    except ValueError:
        print("\nValor inválido. Informe um número e tente novamente.")
        print("\tOPERAÇÃO ENCERRADA.")
        return None, None


    #Início do programa principal:

#Escolher opção no menu de operações:
opcao = 0
while opcao != 3:
    try:
        print("\n== POSSÍVEIS CONVERSÕES ==")
        print("\t1. Celsius para Fahrenheit")
        print("\t2. Celsius para Kelvin")
        print("\t3. Sair")
        
        opcao = int(input("\nO que gostaria de fazer: "))
    except ValueError:
        print("Operação inválido, informe um número da operação e tente novamente.")
        continue

    #Opção 1 - Celsius para Fahrenheit:
    if opcao == 1:
        temp_celsius, temp_fahrenheit = celsius_para_fahrenheit()
        if temp_celsius is not None:
            print(f"\nA temperatura de {temp_celsius:.2f}°C equivale a {temp_fahrenheit:.2f}°F.")
            print("\tOPERAÇÃO ENCERRADA.")

    #Opção 2 - Celsius para Kelvin:
    elif opcao == 2:
        temp_celsius, temp_kelvin = celsius_para_kelvin()
        if temp_celsius is not None:
            print(f"\nA temperatura de {temp_celsius:.2f}°C equivale a {temp_kelvin:.2f}K.")
            print("\tOPERAÇÃO ENCERRADA.")

    #Opção 3 - Sair:
    elif opcao == 3:
        print("\nObrigado pela sua cooperação!!!")
        print("\tPROGRAMA ENCERRADO.\n")
        break

    #Opção inválida:
    else:
        print("Operação inválida, informe um número da operação e tente novamente.")