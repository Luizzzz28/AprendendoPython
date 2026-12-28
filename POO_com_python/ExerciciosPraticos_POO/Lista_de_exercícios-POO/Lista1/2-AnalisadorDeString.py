'''
2. Faça um programa em Python orientado a objetos que, a
partir de uma string digitada pelo usuário, imprima:
◦ O número de caracteres da string;
◦ A string com todas suas letras em maiúsculo;
◦ A string com todas suas letras em minúsculo;
◦ O número de vogais da string;
◦ Se a substring “IFB” aparece no texto (ignorando
maiúsculas/minúsculas).
'''

#Criando classe de Análise de Strings e seus atributos e métodos
class AnalisadorDeString:
    def __init__(self, texto):
        self.texto = texto

    #Método 1 - contar caracteres do texto digitado - len():
    def contar_caracteres(self):
        return len(self.texto)
    #len(...) → é uma função pronta do Python que retorna o comprimento (tamanho) de algo. 
    #No caso, len(self.texto) retorna o número de caracteres na string armazenada em self.texto.
    #Se for uma string, ela retorna o número de caracteres (incluindo espaços, letras, números, pontuação, etc.)
   
    #Método 2 - converte todos os caracteres para maiúsculas - .upper():
    # .upper é um método de string que converte todos os caracteres para maiúsculas
    def maiusculas(self):
        return self.texto.upper()

    #Método 3 - converte todos os caracteres para minúsculas - .lower():
    # .lower é um método de string que converte todos os caracteres para minúsculas.
    def minusculas(self):
        return self.texto.lower()

    #Método 4 - contar as vogais do texto digitado:
    def contar_vogais(self):
        vogais = ["a", "e", "i", "o", "u", "á", "é", "í", "ó", "ú", "ã", "õ"]
        contador = 0
        for letra in self.texto.lower():  # converte para minúsculo
            if letra in vogais:
                contador += 1
        return contador

    #Método 5 - verificar se a subtring "IFB" aparece no texto digitado:
    def contem_ifb(self):
        print("Presença da substring:")
        return "ifb" in self.texto.lower()


# Programa Principal
if __name__ == "__main__":
    texto = input("\nDigite uma string: ")

    analisador = AnalisadorDeString(texto)

    print("\n=== RESULTADOS DA STRING ===")
    print(f"Número de caracteres: {analisador.contar_caracteres()}")
    print(f"Texto em maiúsculas: {analisador.maiusculas()}")
    print(f"Texto em minúsculas: {analisador.minusculas()}")
    print(f"Número de vogais: {analisador.contar_vogais()}")

    if analisador.contem_ifb():
        print("\tA substring 'IFB' aparece no texto.") # --> Se for verdadeira (True)
    else:
        print("\tA substring 'IFB' NÃO aparece no texto.") # --> Se for falsa (False)