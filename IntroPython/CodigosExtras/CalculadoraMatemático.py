"""
Fazer uma calculadora que peça ao usuário escolher uma operação matemática
e pedir um ou dois números, de acordo com a operação. As operações a escolher
estão de acordo com o seguinte menu de opções:

Operações:
    1. Adição
    2. Subtração.
    3. Multiplicação
    4. Divisão
    5. Potência (Exponênciação)
    6. Módulo (Resto da divisão)
    7. Fatorial
    8. Raiz Quadrada
    9. Sair

Após a escolha da operação, calculo e processamento dos dados obtidos, exiba o resultado na tela.
O programa tem que estar em um loop e só encerra quando o usuário escolher
a opção de Sair (opção 9) no menu.
Utilizar funções
"""

# Importar bibliotecas necessárias:
import math

# Funções a utilizar:


# Fazer operação de Adição (opção 1):
def adicao():
    try:
        print("\n\t== OPERAÇÃO DE ADIÇÃO ==\n")
        num1 = float(input("Informe o 1° número: "))
        num2 = float(input("Informe o 2° número: "))
        soma = num1 + num2
        return num1, num2, soma

    except ValueError:
        print("Valor inválido. Informe um número e tente novamente.")
        print("\tOPERAÇÃO ENCERRADA.")
        return None, None, None

    # Fazer operação de Subtração (opção 2):


def subtracao():
    try:
        print("\n\t== OPERAÇÃO DE SUBTRAÇÃO ==\n")
        num1 = float(input("Informe o 1° número: "))
        num2 = float(input("Informe o 2° número: "))
        sub = num1 - num2
        return num1, num2, sub

    except ValueError:
        print("Valor inválido. Informe um número e tente novamente.")
        print("\tOPERAÇÃO ENCERRADA.")
        return None, None, None

    # Fazer operação de Multiplicação (opção 3):


def multiplicacao():
    try:
        print("\n\t== OPERAÇÃO DE MULTIPLICAÇÃO ==\n")
        num1 = float(input("Informe o 1° número: "))
        num2 = float(input("Informe o 2° número: "))
        multi = num1 * num2
        return num1, num2, multi

    except ValueError:
        print("Valor inválido. Informe um número e tente novamente.")
        print("\tOPERAÇÃO ENCERRADA.")
        return None, None, None

    # Fazer operação de Divisão (opção 4):


def divisao():
    try:
        print("\n\t== OPERAÇÃO DE DIVISÃO ==\n")
        num1 = float(input("Informe o 1° número: "))
        num2 = float(input("Informe o 2° número: "))

        # Verificar se o divisor (num2) é zero:
        if num2 == 0:
            return num1, num2, "Erro: Não é possível dividir por zero"

        else:
            divi = num1 / num2
            return num1, num2, divi

    except ValueError:
        print("Valor inválido. Informe um número e tente novamente.")
        print("\tOPERAÇÃO ENCERRADA.")
        return None, None, None

    # Fazer operação de Potência (opção 5):


def potencia():
    try:
        print("\n\t== OPERAÇÃO DE POTÊNCIA ==\n")
        num1 = float(input("Informe o 1° número: "))
        num2 = float(input("Informe o 2° número: "))
        pote = num1**num2
        return num1, num2, pote

    except ValueError:
        print("Valor inválido. Informe um número e tente novamente.")
        print("\tOPERAÇÃO ENCERRADA.")
        return None, None, None

    # Fazer operação de Módulo (opção 6)


def modulo():
    try:
        print("\n\t== OPERAÇÃO DE MÓDULO ==\n")
        num1 = float(input("Informe o 1° número: "))
        num2 = float(input("Informe o 2° número: "))

        # Verificar se o divisor (num2) é zero:
        if num2 == 0:
            return num1, num2, "Erro: Não é possível dividir por zero"

        else:
            resto = num1 % num2
            return num1, num2, resto

    except ValueError:
        print("Valor inválido. Informe um número e tente novamente.")
        print("\tOPERAÇÃO ENCERRADA.")
        return None, None, None

    # Fazer operação de Fatorial (opção 7)


def fatorial():
    try:
        print("\n\t== OPERAÇÃO DE FATORIAL ==\n")
        numfat = int(input("Informe o número inteiro para calcular o fatorial: "))

        # Verificar se o número é negativo ou positivo:
        if numfat < 0:
            return numfat, "Erro: Não existe fatorial de número negativo."

        else:
            fat = math.factorial(numfat)
            return numfat, fat

    except ValueError:
        print("Valor inválido. Informe um número inteiro e tente novamente.")
        print("\tOPERAÇÃO ENCERRADA.")
        return None, None

    # Fazer operação de Raiz Quadrada (opção 8)


def raiz_quadrada():
    try:
        print("\n\t== OPERAÇÃO DE RAIZ QUADRADA ==\n")
        num_raiz = float(input("Informe o número para calcular a raiz quadrada: "))

        # Verificar se o número é negativo ou positivo:
        if num_raiz < 0:
            return num_raiz, "Erro: Não existe raiz quadrada de número negativo."

        else:
            raiz = math.sqrt(num_raiz)
            return num_raiz, raiz

    except ValueError:
        print("Valor inválido. Informe um número e tente novamente.")
        print("\tOPERAÇÃO ENCERRADA.")
        return None, None

    # Início do programa:


# Escolher opção no menu de operações:
opcao = 0
while opcao != 9:
    # Escolher Operação:
    try:
        print("\n== POSSÍVEIS OPERAÇÕES ==")
        print("\t1. Adição")
        print("\t2. Subtração")
        print("\t3. Multiplicação")
        print("\t4. Divisão")
        print("\t5. Potência")
        print("\t6. Módulo (Resto da divisão)")
        print("\t7. Fatorial")
        print("\t8. Raiz Quadrada")
        print("\t9. Sair")

        opcao = int(input("\nEscolhe uma operação matemática do menu: "))
    except ValueError:
        print("Operação inválido, informe um número da operação e tente novamente.")
        continue

    # Opção 1 - Adição
    if opcao == 1:
        num1, num2, resultado = adicao()
        print(f"\tResultado da soma: {num1:.2f} + {num2:.2f} = {resultado:.2f}")
        print("\nOPERAÇÃO ENCERRADA.")

    # Opção 2 - Subtração:
    elif opcao == 2:
        num1, num2, resultado = subtracao()
        print(f"\tResultado da subtração: {num1:.2f} - {num2:.2f} = {resultado:.2f}")
        print("\nOPERAÇÃO ENCERRADA.")

    # Opção 3 - Multiplicação:
    elif opcao == 3:
        num1, num2, resultado = multiplicacao()
        print(
            f"\tResultado da multiplicação: {num1:.2f} × {num2:.2f} = {resultado:.2f}"
        )
        print("\nOPERAÇÃO ENCERRADA.")

    # Opção 4 - Divisão:
    elif opcao == 4:
        num1, num2, resultado = divisao()
        # Verificar se o resultado é uma string (mensagem de erro) ou um número:
        if isinstance(resultado, str):  # Se for string para a mensagem de erro
            print(f"\t{resultado}")

        else:  # Se for número para resultado da operação
            print(f"\tResultado da divisão: {num1:.2f} ÷ {num2:.2f} = {resultado:.2f}")

        print("\nOPERAÇÃO ENCERRADA.")

    # Opção 5 - Potência:
    elif opcao == 5:
        num1, num2, resultado = potencia()
        print(f"\tResultado da potência: {num1:.2f} ^ {num2:.2f} = {resultado:.2f}")
        print("\nOPERAÇÃO ENCERRADA.")

    # Opção 6 - Módulo:
    elif opcao == 6:
        num1, num2, resultado = modulo()
        # Verificar se o resultado é uma string (mensagem de erro) ou um número:
        if isinstance(resultado, str):  # Se for string para a mensagem de erro
            print(f"\t{resultado}")

        else:  # Se for número para resultado da operação
            print(f"\tResultado do módulo: {num1:.2f} % {num2:.2f} = {resultado:.2f}")

        print("\nOPERAÇÃO ENCERRADA.")

    # Opção 7 - Fatorial:
    elif opcao == 7:
        numfat, resultado = fatorial()
        # Verificar se o resultado é uma string (mensagem de erro) ou um número:
        if isinstance(resultado, str):  # Se for string para a mensagem de erro
            print(f"\t{resultado}")

        else:  # Se for número para resultado da operação
            print(f"\tResultado do fatorial: {numfat}! = {resultado:.2f}")

        print("\nOPERAÇÃO ENCERRADA.")

    # Opção 8 - Raiz Quadrada:
    elif opcao == 8:
        num_raiz, resultado = raiz_quadrada()
        # Verificar se o resultado é uma string (mensagem de erro) ou um número:
        if isinstance(resultado, str):  # Se for string para a mensagem de erro
            print(f"\t{resultado}")

        else:  # Se for número para resultado da operação
            print(f"\tResultado da raiz quadrada: √{num_raiz:.2f} = {resultado:.2f}")

        print("\nOPERAÇÃO ENCERRADA.")

    # Opção 9 - Sair:
    elif opcao == 9:
        print("\nObrigado pela sua cooperação!!!")
        print("\tPROGRAMA ENCERRADO.\n")
        break

    # Opção Inválida:
    else:
        print("Opção inválida, tente novamente.")
