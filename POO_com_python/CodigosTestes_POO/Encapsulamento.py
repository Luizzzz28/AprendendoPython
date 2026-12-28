#Encapsulamento
'''Consiste em ocultar os detalhes internos de uma classe e
controlar o acesso aos seus dados — protegendo o estado do
objeto e expondo apenas o necessário.
Implementado por:
■ Modificadores de acesso (por convenção);
■ Atributos privados e protegidos (geralmente privados);
■ Métodos getters e setters (geralmente públicos).
    getters: usado para ler e pegar o valor de um atributo privado ou protegido
    setters: ... modificar o valor desse atributo de forma controlada.
    
■ Por que usar encapsulamento?
    ■ Protege os dados internos do objeto contra acessos ou modificações incorretas;
    ■ Permite validações e regras ao acessar ou alterar atributos;
    ■ Facilita a manutenção e evolução do código (pode mudar internamente sem afetar quem usa a classe).
'''

class ContaBancaria:
    def __init__(self, titular, saldo_inicial):
        self.titular = titular # público
        self.__saldo = saldo_inicial # privado

    def depositar(self, valor):
        if valor > 0:
            self.__saldo += valor

    def sacar(self, valor):
        if 0 < valor <= self.__saldo:
            self.__saldo -= valor

    def get_saldo(self):
        return self.__saldo
    
    def set_saldo(self, novo_saldo):
        if novo_saldo >= 0:
            self.__saldo = novo_saldo

#Criando objeto:
conta = ContaBancaria("Ana", 1000)

print("Responsável pela conta titular: ", conta.titular) # Acesso direto (ok) --> Responsável pela conta titular: Ana

# print(conta.__saldo) # ERRO! atributo privado --> Não pode acessar, seu tonto

print(f"\nSaldo atual de {conta.titular}: {conta.get_saldo()}") # Acesso indireto via getter --> Saldo atual Ana: 1000
conta.set_saldo(1500) # Modificação via setter --> 1000 passa a ser 1500 após modificação via setter
print(f"Saldo pós alteração: {conta.get_saldo()}") # Saldo pós alteração: 1500

#Fazer deposito e saque:
conta.depositar(500)
print(f"Saldo pós deposito: {conta.get_saldo()}") # Saldo pós deposito: 2000

conta.sacar(200)
print(f"Saldo pós saque: {conta.get_saldo()}") # Saldo pós saque: 1800