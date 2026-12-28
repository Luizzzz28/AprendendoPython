#Herença Múltipla
'''■ Outra forma do Python suportar muitas classes, são as heranças múltiplas, ou seja, uma classe 
pode herdar de duas ou mais classes ao mesmo tempo.'''

#Exemplo de herança múltipla:
print("\tHERENÇA MÚLTIPLA")
class A:
    def metodo_a(self):
        print("Método da classe A")

class B:
    def metodo_b(self):
        print("Método da classe B")

class C(A, B): # --> Classe C herda de A e B
    def metodo_c(self):
        print("Método da classe C")

#Criando um objeto da classe C
obj = C()
print("Chamando métodos da classe C:")
obj.metodo_a() # Chamando método da classe A
obj.metodo_b() # Chamando método da classe B
obj.metodo_c() # Chamando método da classe C
print()

'''■ Quando duas superclasses têm o mesmo método, o Python resolve isso usando o MRO
(Method Resolution Order) — ou seja, a ordem das classes entre parênteses importa.
Isso quer dizer que o Python vai procurar o método na primeira classe, depois na segunda classe, 
e assim por diante.'''

#Exemplo de herança múltipla com métodos iguais:
print("\tHERENÇA MÚLTIPLA COM MÉTODOS IGUAIS")
class A:
    def falarClasse(self):
        print("Classe A")

class B:
    def falarClasse(self):
        print("Classe B")

#Para ordem: A depois B
class C(A, B): #Classe C herda de PRIMEIRO de A, depois de B
    pass

#Criando um objeto da classe C
c = C()
print("Chamando método falarClasse da classe C para A:")
c.falarClasse() # Chamando método da classe A, pois A está antes de B na herança - Saída: Classe A

#Para ordem: B depois A
class C(B, A): #Classe C herda de PRIMEIRO de B agora, que era antes de A
    pass

#Criando um objeto da classe C
c = C()
print("\nChamando método falarClasse da classe C para B:")
c.falarClasse() # Chamando método da classe B, pois B está antes de A na herança - Saída: Classe B
print()

#Exemplo principal - Caveleiros do Zodíaco:
print("\tOS CAVELEIROS DO ZODÍACO")
class GuerreiroArmado:
    def __init__(self, armadura):
        self.armadura = armadura

    def vestir_armadura(self):
        print(f"Vestindo a armadura de {self.armadura}!")

    def atacar(self):
        print("Atacando com a força da armadura!")

class PoderCosmico:
    def __init__(self, nivel_cosmico):
        self.nivel_cosmico = nivel_cosmico
        
    def liberar_cosmo(self):
        print(f"Liberando cosmo no nível {self.nivel_cosmico}!")

    def atacar(self):
        print("Atacando com o poder do cosmo!")

# Herança múltipla
class Cavaleiro(GuerreiroArmado, PoderCosmico):
    def __init__(self, nome, armadura, nivel_cosmico):
        GuerreiroArmado.__init__(self, armadura)
        PoderCosmico.__init__(self, nivel_cosmico)
        self.nome = nome

    def apresentar(self):
        print(f"Eu sou {self.nome}, Cavaleiro de {self.armadura}!")

#Podemos escolher sobrescrever o método atacar ou usar o da superclasse
#Aqui, vamos usar o método atacar da classe GuerreiroArmado (primeira da herança)

# Teste
seiya = Cavaleiro("Seiya", "Pégaso", 9000)
seiya.apresentar()
seiya.vestir_armadura()
seiya.liberar_cosmo()
seiya.atacar() #Chama o método atacar da classe GuerreiroArmado porque está primeiro na herança
seiya.__class__.__bases__[1].atacar(seiya) #Chama o método atacar da classe PoderCosmico
print()
