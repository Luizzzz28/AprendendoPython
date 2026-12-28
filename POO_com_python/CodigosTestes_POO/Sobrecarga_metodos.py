#Sobrecarga de Métodos:
'''■ Sobrecarga de métodos é um conceito onde uma classe pode ter vários métodos com o mesmo nome, mas
com assinaturas diferentes (isto é, o número ou tipo de parâmetros são diferentes).
Isso é comum em linguagens como Java, mas em Python o conceito funciona de maneira diferente, pois o
Python não suporta sobrecarga de métodos diretamente como outras linguagens;

■ Em Python, a sobrecarga de métodos não é suportada de forma nativa como em outras linguagens (Java, 
C++), mas podemos simular a sobrecarga usando diferentes formas de Sobrecarga de Métodos:
    ■ Argumentos variáveis (*args);
    ■ Verificação de tipos;
    ■ Parâmetros padrão.

■ ARGUMENTOS VARIÁVEIS (*args): forma de simular a sobrecarga usando argumento '*args' (para parâmetros 
posicionais), que permite que um método aceite um número variável de argumentos.'''

#Exemplo de uso do '*args':
class Calculadora:
    def somar(self, *args): # --> simula a sobrecarga para parâmetros posicionais
        return sum(args)
    
# Testando a sobrecarga para '*args':
print("\nARGUMENTOS VARIÁVEIS (*args):")
calc = Calculadora()
print("1 + 2 =", calc.somar(1, 2)) # 3
print("1 + 2 + 3 + 4 =", calc.somar(1, 2, 3, 4)) # 10
#Ambos irão somar automáticamente, sem precisar de uma variável de soma.

'''
■ VERIFICAÇÃO DE TIPOS: abordagem capaz de verificar o tipo dos argumentos passados e, com isso, poder
alterar o comportamento do método. 
Isso simula a sobrecarga, pois o comportamento do método será adaptado conforme o tipo de argumento.'''

#Exemplo de uso de verificação:
class Operacoes:
    def somar(self, a, b):
        if isinstance(a, int) and isinstance(b, int): # Ambos inteiros
            return a + b
        
        elif isinstance(a, str) and isinstance(b, str): # Ambos strings
            return a + " " + b
        
        else:
            return "Operação inválida: os argumentos devem ser ambos inteiros ou ambos strings."

# Testando a sobrecarga de verificação:
print("\nVERIFICAÇÃO DE TIPOS:")
op = Operacoes()
print("3 + 4 =", op.somar(3, 4)) # 7
print("Mensagem:", op.somar("Olá", "Mundo")) # "Olá Mundo"
print(op.somar(3, "Mundo")) # Operação inválida: os argumentos devem ser ambos inteiros ou ambos strings.

'''
■ isinstance() é uma função embutida do Python usada para verificar se um objeto é instância de uma
classe (ou de uma tupla de classes);
■ Sintaxe: isinstance(objeto, classe_ou_tupla_de_classes)
'''

#Exemplo de uso do isinstance():
print("\nUso do isinstance:")
class Pessoa:
    pass

class Aluno(Pessoa):
    pass

p = Pessoa()
a = Aluno()

print("'p' é uma instância de Pessoa:", isinstance(p, Pessoa)) # True
print("Enquanto 'a':", isinstance(a, Pessoa)) # True (Aluno herda de Pessoa)
print()
print("'a' é uma instância de Aluno:", isinstance(a, Aluno)) # True
print("Enquanto 'p':", isinstance(p, Aluno)) # False --> não tem instãncia 'p' para classe Aluno
print()

print("Verificação int, float, str, bool:")
print("10 é um inteiro (int):", isinstance(10, int)) # True
print("'texto' é uma string (str):", isinstance("texto", str)) # True
print("3.14 é um ponto flutuante (float):", isinstance(3.14, float)) # True
print("True é um booleano (bool):", isinstance(True, bool)) # True

print("\nIncorretos:")
print("10 é uma string:", isinstance(10, str)) # False --> 10 não é uma string
print("'palavra' é uma inteiro:", isinstance("palavra", int)) # False --> palavra não é um inteiro
print("9.11 é um booleano:", isinstance(9.11, bool)) # False --> 9.11 não é um booleano
print("True é uma ponto flutuante:", isinstance(True, float)) # False --> True não é um ponto flutuante
print()

'''
■ PARÂMETROS PADRÃO: São parâmetros que têm um valor predefinido e podem ser omitidos ao chamar a função
ou método;
■ Sintaxe básica: def funcao(param1, param2=valor_padrao)'''

#Exemplo 1 de uso de parâmetros padrão:
class Saudacao:
    def cumprimentar(self, nome = "Visitante"): # --> parâmetro padrão
        return f"Olá, {nome}!"

# Testando a sobrecarga de parâmetros padrão:
print("PARÂMETROS PADRÃO - Exemplo 1:")
saudacao = Saudacao()
print(saudacao.cumprimentar("Alice")) # Olá, Alice!
print(saudacao.cumprimentar()) # Olá, Visitante! (usa o valor padrão)

#Exemplo 2 de uso de parâmetros padrão:
class Calculadora:
    def operar(self, a = 0, b = 0, operacao = "+"): # --> parâmetros padrão
        if operacao == "+":
            return a + b

        elif operacao == "-":
            return a - b

        elif operacao == "*":
            return a * b

        elif operacao == "/" and b != 0:
            return a / b
        
        else:
            return "Operação inválida ou divisão por zero, não possível fazer divisão."

# Testando a sobrecarga de parâmetros padrão:
print("\nPARÂMETROS PADRÃO - Exemplo 2:")
calc = Calculadora()

print("0 + 0 =", calc.operar()) # 0 + 0 = 0
print("5 + 0 =", calc.operar(5)) # 5 + 0 = 5
print("5 + 3 =", calc.operar(5, 3)) # 5 + 3 = 8
print("5 - 3 =", calc.operar(5, 3, "-")) # 5 - 3 = 2
print("5 * 3 =", calc.operar(5, 3, "*")) # 5 * 3 = 15
print("5 / 0 =", calc.operar(5, 0, "/")) # divisão por zero, não é possível fazer divisão.
print("5 / 2 =", calc.operar(5, 2, "/")) # 5 / 2 = 2.5
print()
