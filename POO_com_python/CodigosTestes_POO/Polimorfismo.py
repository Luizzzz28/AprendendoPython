#Polimorfismo
'''■ Polimorfismo significa “muitas formas”. É a capacidade de diferentes classes responderem a 
uma mesma mensagem (ou chamada de método) de formas específicas. Ou seja, objetos de classes 
diferentes podem ser usados através da mesma interface (mesmo nome de método), mas com comportamentos
diferentes.
Isso quer dizer que o mesmo método pode ter comportamentos diferentes dependendo da classe que o 
implementa.'''

#Exemplo principal de polimorfismo - Dragon Ball:
print("\tPOLIMORFISMO COM DRAGON BALL")
class Personagem:
    def atacar(self):
        print("Personagem genérico atacando!")

class Goku(Personagem): #Classe Goku herda de Personagem
    def atacar(self):
        print("Goku lança um Kamehameha!")

class Vegeta(Personagem): #Classe Vegeta herda de Personagem
    def atacar(self):
        print("Vegeta dispara um Final Flash!")

class Freeza(Personagem): #Classe Freeza herda de Personagem
    def atacar(self):
        print("Freeza usa o Death Beam!")

'''Aqui a seguir, é onde o polimorfismo acontece, pois o método atacar() 
é chamado de forma genérica, mas cada personagem tem sua própria implementação.
atacar() --> iniciar_batalha(parâmetro) --> == goku.atacar() ou vegeta.atacar() ou freeza.atacar()'''
def iniciar_batalha(personagem):
    personagem.atacar()

#Testando polimorfismo
person = Personagem()
goku = Goku()
vegeta = Vegeta()
freeza = Freeza()

iniciar_batalha(person) # Personagem genérico atacando!
iniciar_batalha(goku) # Goku lança um Kamehameha!
iniciar_batalha(vegeta) # Vegeta dispara um Final Flash!
iniciar_batalha(freeza) # Freeza usa o Death Beam!
print()

'''
■ Benefícios do polimorfismo:
 ■ Flexibilidade: permite usar objetos de diferentes classes de forma intercambiável;
 ■ Reuso de código: funções/métodos funcionam para várias classes sem alteração;
 ■ Desacoplamento: reduz dependência do código em implementações específicas;
 ■ Facilidade de manutenção: mudanças nas subclasses não afetam o código que as usa;
 ■ Interface uniforme: objetos diferentes respondem aos mesmos métodos, simplificando o código.
'''