#Redefinição ou Sobrescrita de Métodos:
'''Sobrescrita de métodos (override) ocorre quando uma subclasse define um método com o mesmo nome da
superclasse, substituindo seu comportamento.
Em Python, ocorre automaticamente se a subclasse declarar um método com o mesmo nome. A sobrescrita só
acontece se o nome do método for o mesmo e a quantidade de parâmetros for compatível;

Por que usar sobrescrita?
 ■ Altera ou especializa o comportamento da superclasse;
 ■ Cria métodos mais adequados ao contexto da subclasse;
 ■ Para aplicar o polimorfismo — objetos diferentes respondem ao mesmo método com comportamentos distintos.
'''

#Ex.1:
class Animal:
    def __init__(self, nome):
        self.nome = nome

    def emitir_som(self):
        print(f"{self.nome} faz um som genérico.")

class Cachorro(Animal):
    def emitir_som(self): # Sobrescrevendo método da superclasse
        print(f" {self.nome} diz: Au au!")

class Gato(Animal):
    def emitir_som(self):
        print(f" {self.nome} diz: Miau!")

# Criando objetos
animal = Animal("Animal genérico")
cachorro = Cachorro("Rex")
gato = Gato("Mimi")

# Emitindo som para cada objeto:
animal.emitir_som() # Animal genérico faz um som genérico.
cachorro.emitir_som() # Rex diz: Au au!
gato.emitir_som() # Mimi diz: Miau!
print()

'''
Obs:
■ Às vezes, ao querer sobrescrever um método sem perder o comportamento original. Use super() para chamar
o método da superclasse:
'''

#Ex.Observação:
class Pessoa:
    def apresentar(self):
        print("Olá, sou uma pessoa.")

class Professor(Pessoa):
    def apresentar(self): # Sobrescreve o método
        print("Olá, sou um professor")

class Professor(Pessoa):
    def apresentar(self):
        super().apresentar() # Chama o método da superclasse
        print("E também sou um professor")

p = Pessoa()
p.apresentar()
prof = Professor()
prof.apresentar()
