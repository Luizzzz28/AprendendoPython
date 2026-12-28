#Herança:
'''princípio da POO que permite criar uma nova classe (subclasse/filha) a partir de uma classe existente
(superclasse/mãe), reaproveitando código e facilitando a organização;
■ Como funciona:
■ A subclasse herda atributos e métodos da superclasse;
■ Pode adicionar novos atributos/métodos;
■ Pode sobrescrever (ou redefinir) métodos da superclasse
para modificar o comportamento.

■ super(): função embutida em Python que retorna uma referência à superclasse (ou classe pai) da classe 
atual. É usada principalmente para chamar métodos da superclasse, especialmente dentro de construtores
(__init__) e métodos sobrescritos;

■ Por que usar super()?
 ■ Evita repetir código que já está na superclasse;
 ■ Garanti que a lógica da classe mãe seja preservada;
 ■ Torna o código mais flexível e seguro, principalmente em herança múltipla.
'''

#Subclasse x Superclasse - Ex.1:
class Pessoa:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

    def apresentar(self):
        print(f"Nome: {self.nome}, Idade: {self.idade}")

class Aluno(Pessoa): # Herda de Pessoa
    def __init__(self, nome, idade, matricula):
        super().__init__(nome, idade) # super(). Comando que Reaproveita o construtor da superclasse
        self.matricula = matricula # Novo atributo da subclasse

    def estudar(self): # Novo método exclusivo da subclasse
        print(f"{self.nome} está estudando. Matrícula: {self.matricula}")
        
p = Pessoa("Ana", 30)
p.apresentar() # Nome: Ana, Idade: 30
a = Aluno("Bruno", 20, "2025A")
a.apresentar() # Método herdado da superclasse
a.estudar() # Método da subclasse
print()

#Ex.2:
class Pessoa:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

class Aluno(Pessoa):
    def __init__(self, nome, idade, matricula):
        super().__init__(nome, idade)
        self.matricula = matricula

class Aluno(Pessoa): 
    def __init__(self, nome, idade, matricula):
        self.nome = nome
        self.idade = idade
        self.matricula = matricula

class Pessoa:
    def falar(self):
        print("Pessoa está falando.")

class Professor(Pessoa):
    def falar(self):
        super().falar() # Chama o método da classe mãe
        print("Professor está explicando.")
        
#Para Pessoa:
p = Pessoa()
p.falar()

#Para Professor
prof = Professor()
prof.falar()
print()
