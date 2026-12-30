'''
Conceitos de POO:
Classes: agrupamentos que descrevem todos os objetos de um único tipo, criados e moldados prontos para serem
utilizados do programa a ser desenvolvido. Ex: Carro

Objetos: elementos do mundo real para o mundo da programação criado a partir de uma classe. É algo que se
visualiza, se utiliza e assume um papel no domínio do problema. Ex: Fusca 1964. (pertence a classe Carro)

Atributos: características do objeto ou da classe, chamados de instância. Ex: ano de fabricação e marca
Tipos de atributos: de Objeto, de Classe, Estáticos ou constantes, e Dinâmicos.

Métodos: são os comportamentos do objeto ou da classe. Ex: locomover, andar, mudar, atualizar...
Tipos de Métodos: de Instância, de Classe e Estáticos.
'''

#EXEMPLOS:
class Carro:
    def __init__(self,cor, marca):
        #atributos do objeto da classe
        self.cor = cor
        self.marca = marca

#Inserir as caractéristicas para os objetos criados e mostrar:
print("\n\t!!! PERSONALIZE SEU CARRO !!!")
var_cor = input("\nQual sua cor para o carro: ")
var_marca = input("Qual sua marca para o carro: ")

#Criando objeto:
meu_carro = Carro(cor = var_cor, marca = var_marca)
print("\n\t!!! SEU CARRO PERSONALIZADO !!!")
print(f"\nCor para o carro: {meu_carro.cor}")
print(f"Marca para o carro: {meu_carro.marca}")

#exit("Fim por enquanto")

#Criando uma classe
class Pessoa:
    def __init__(self, nome, idade): #__init__ - Método contrutor
        #atributos (características) do objeto da classe
        self.nome = nome 
        self.idade = idade
        #Método dos atributos (instâncias) criados:
    def saudacao(self):
        print(f"\nOlá {self.nome}, você tem {self.idade} anos de vida.\n")

#Inserir os dados quaisquer dos objetos criado para classe Pessoa e exibir ao usuário:
nome = input("\nQual é seu nome: ")
id = int(input("Qual é sua idade: "))

#objeto "p" da classe Pessoa recebe nome e id, e chama função/método "saudacao"
p = Pessoa(nome, id)
p.saudacao()

#*** Tipos de Atributos ***
#Atributo de Classe:
''' Definidos diretamente na classe, compartilhados entre todas as instâncias da classe
Usados para representar valores comuns a todos os objetos. '''

class Livro:
    idioma = "Português" # --> Esse é o atributo para classe

    def __init__(self, titulo):
        self.titulo = titulo # --> atributo da instância (objeto)

liv = Livro("Os Lusíadas") # Esse é o título 
print(f"Titulo do livro: {liv.titulo}")
print(f"Idioma do livro: {liv.idioma}") #Atributo de classe

#Atributo Estático ou Constante:
''' Atributos de classe que, por convenção, não devem ser alterados,
não tem constantes reais, mas usa convenção (letras maiúsculas). '''

class Config:
    VERSAO = "1.0.0" #Estático (por convenção) --> Não se altera
    AUTOR = "Equipe Python"

print("\nConfiguração atual pós atualização:")
print(f"\tVersão: {Config.VERSAO}") #1.0.0
print(f"\tAutor: {Config.AUTOR}") #Equipe Python

#Atributos Dinâmicos:
'''Criados em tempo de execução, adicionando diretamente ao objeto. '''

class Animal:
    def __init__(self, especie):
        self.especie = especie

a = Animal("Cachorro")
print("\nQue animal é esse:", a.especie) #Atributo Dinâmico "especie" para objeto "cachorro"

#Outras formas: suponhamos que recebemos os dados que são externos (ex: de um formulário)
#Esses são os atributos dinâmicos:
a.nome = "Rex"
a.idade = 5

print(f"Nome do animal: {a.nome}")
print(f"Idade do animal: {a.idade} anos")

print("\n\t!!! FIM DO PROGRAMA !!!")