#Comandos usando Try: e Except:

'''Algoritmo que solicite um número ao usuário, faça a divisão
10/0, e trate qualquer erro, e mostre uma mensagem amigável
se o usuário informar 0 ou digitar algo inválido. '''

try:
  num = int(input("Informe um número inteiro diferente de 0 para a operação de divisão: ")) # Digite 0 para simular erro
  resultado = 10 / num # Pode causar ZeroDivisionError se num = 0
  print(f"Resultado da divisão: {resultado}")
except ZeroDivisionError:
  print("\nErro: \n\tDivisão por zero ou entrada inválida. Por favor, tente novamente.")