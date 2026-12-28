#Modificadores de Acessos
'''Os modificadores de acesso controlam o acesso aos atributos e métodos de uma classe, 
evitando a inconsistência nos valores nos objetos.
Principais modificadores: 
■ public --> Acessível para todo mundo e qualquer lugar;
■ protect --> Acessível por classes e subclasses (por convenção);
■ private --> Retrito à própria classe (name mangling), não deve ser acessado nem por
subclasses, ideal para segurança e encapsulamento real.

name mangling: mecanismo do python que altera automaticamente o nome de atributos ou métodos 
que começam com dois underscores (__), para tornar difícil o acesso externo e evitar conflitos com subclasses.
'''

#Exemplos:

#Atributo Privado:
class Pessoa:
    def __init__(self, nome):
        self.__nome = nome # atributo privado
        #o Python transforma "__nome" em --> _Pessoa__nome

#Significa que
p = Pessoa("Ana")
# Acesso direto falha
#print(p.__nome) # --> AttributeError
# Mas ainda é acessível por:
print("Atributo acessado:", p._Pessoa__nome) # Ana


class Conta:
    def __init__(self, titular, saldo):
        self.titular = titular # público
        self._banco = "Banco XYZ" # protegido (convenção)
        self.__saldo = saldo # privado (name mangling)
    def exibir_saldo(self):
        print(f"Saldo: R$ {self.__saldo:.2f}")

conta = Conta("João", 1000)
print("\nResposável pela conta:", conta.titular) # OK: público --> Resposável pela conta: João
print("Nome do banco:", conta._banco) # OK, mas uso interno por convenção --> Nome do banco: Banco XYZ

# print(conta.__saldo) # ERRO: atributo privado --> Não pode ser acessado seu tonto

# Forma de acessar atributo privado (não recomendado)
print("Saldo disponível:", conta._Conta__saldo) # Acesso por name mangling --> Saldo disponível: 1000


class Conta:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.__saldo = saldo

    def exibir_saldo(self): # público
        print(f"\nSaldo de {self.titular}: R$ {self.__saldo:.2f}")
        self._log_acesso() # usando método protegido
        self.__validar_saldo() # usando método privado

    def _log_acesso(self): # protegido
        print("Acesso registrado.")

    def __validar_saldo(self): # privado
        print("Saldo validado.")

#Criando objeto:
c = Conta("João", 1000)

c.exibir_saldo() # OK: método público --> Saldo: R$ 1000
c._log_acesso() # OK, mas não recomendado fora da classe/subclasse --> Acesso registrado.

# c.__validar_saldo() # ERRO: método privado --> Não pode ser acessado seu tonto

c._Conta__validar_saldo() # OK, via name mangling --> Saldo validado.
