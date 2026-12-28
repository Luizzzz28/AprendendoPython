'''
Referência de Memória:
Declaramos uma variável para associar a um
objeto, na verdade essa variável não guarda o objeto, e sim
uma maneira de acessá-lo, chamada de referência.
'''

#Criando classe:
class ContaBancaria:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo

    #Método para os atributos:
    def exibir_saldo(self):
        print(f"{self.titular} tem R$ {self.saldo:.2f} de saldo.")

#Criando os objetos:
minhaConta = ContaBancaria("João", 3000.00)
suaConta = ContaBancaria("Maria", 1500.50)

#Mostrando os dados na tela:
minhaConta.exibir_saldo()
suaConta.exibir_saldo()
print()

'''
■ Quando instanciamos uma Conta, nessa situação
“minhaConta”, refere-se a um objeto que está na memória;
■ Lembrar, uma variável nunca é um objeto.
minhaConta -> Memória
suaConta -> Outra memória

minhaConta + suaConta -> Memória
os dois apontam para o mesmo objeto
'''

minhaConta = ContaBancaria("João", 3000.00)
suaConta = minhaConta #suaConta --> minhaConta --> ContaBancaria

#Validação:
print("Minha conta é sua conta: ", minhaConta is suaConta) #True
print()

#Outras formas:
class ContaBancaria:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo

    def __eq__(self, other):
        return self.titular == other.titular and self.saldo == other.saldo

#Objetos diferentes com os mesmo dados:
minhaConta = ContaBancaria("João", 1500.00)
suaConta = ContaBancaria("João", 1500.00)

#Validação:
print("Minha conta é igual sua conta: ", minhaConta == suaConta) #True por igualdade de conteúdo
print("Minha conta é sua conta: ", minhaConta is suaConta) #False, objetos distintos e diferentes
print("Possuímos os mesmo dados bancários mas somos pessoas diferentes.\n")
