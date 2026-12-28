#Relações:
#As relações descrevem como objetos ou classes se conectam entre si.
'''Objetos não existem isolados:
São formados por outros objetos; Objetos usam outros objetos;
Um programa OO possui vários objetos que interagem entre si;
Modelagem define quais objetos usamos em um programa e como eles se relacionam'''

#Tipos de Relacionamentos com os Objetos:
'''
■ Associação, Composição e Agregação:
    ■ Um objeto pode conter outros objetos;
    ■ Carro (motor, pneu, porta).

■ Dependência:
    ■ Objetos podem USAR outros objetos;
    ■ Trem usa estrada de ferro.

    
ASSOCIAÇÃO: relação estável entre duas classes, onde uma mantém referência direta à outra. Ambas as 
classes podem existir independentemente, ou seja, podem ter ciclos de vida diferente, mas uma conhece
a outra e interage e colabora com ela.

■ Exemplo: Um Professor está associado a um Departamento, mas ambos podem existir separadamente.
■ O Professor possui uma referência ao Departamento. --> Professor --------- Departamento

COMPOSIÇÃO: tipo forte de associação (ligação) em que uma classe "contém" outra como parte integrante de
sua existência — ou seja, se o objeto "pai" for destruído, os objetos "filhos" também são, controlando o
ciclo de vida das outras partes.

■ Exemplo: Um livro contém capítulos. --> Capítulo é parte essencial de livro; Se não existir capítulo,
não existe livro (capítulo não existe fora de livro). Portanto, Livro é composto de 1 ou mais capítulos
OBRIGATÓRIAMENTE para existir.

AGREGAÇÃO: associação (ligação) mais fraca que a composição. Os objetos podem existir independentemente
da classe agregadora, ou seja, podem ter ciclos de vida diferente;

■ Exemplo: Carro contém Pneu, Motor e Porta. --> Não são partes essenciais do carro.
■ Retirando as portas ou pneus --> um carro continua sendo um carro;
** Obs: Motor é essencial para o Carro funcionar **
■ Pneus/Portas existem como objetos independentes.

DEPENDÊNCIA: relação mais fraca entre classes, ocorrida quando uma classe usa outra de forma temporária,
normalmente como parâmetro em métodos, ou em instâncias locais. Ou seja, uma classe depende da outra para
executar alguma tarefa, mas não mantém uma relação contínua ou fixa com ela.

Exemplo: Trem usa Estrada de Ferro para se locomover, por tanto Trem necessita da Estrada de Ferro para
realizar sua ação principal.
'''

#******************
#Associação:
class Departamento:
    def __init__(self, nome):
        self.nome = nome

class Professor:
    def __init__(self, nome, departamento):
        self.nome = nome
        self.departamento = departamento # Associação com Departamento
    def exibir_info(self):
        print(f"Professor: {self.nome}")
        print(f"Departamento: {self.departamento.nome}")

print("\n\tASSOCIAÇÃO")
# Criando o departamento
dep_comp = Departamento("Computação")
# Criando o professor associado ao departamento
prof = Professor("Henrique", dep_comp)
# Exibindo informações
prof.exibir_info()

print("\n\tCOMPOSIÇÃO")
class Capitulo:
    def __init__(self, titulo, numero):
        self.titulo = titulo
        self.numero = numero

    def exibir(self):
        print(f"Capítulo {self.numero}: {self.titulo}")

class Livro:
    def __init__(self, titulo):
        self.titulo = titulo
        self.capitulos = [] # Composição: o Livro contém os Capítulos

    def adicionar_capitulo(self, titulo):
        numero = len(self.capitulos) + 1
        cap = Capitulo(titulo, numero)
        self.capitulos.append(cap)

    def exibir_livro(self):
        print(f"Livro: {self.titulo}")
        for cap in self.capitulos:
            cap.exibir()

# Criando o livro com capítulos
livro = Livro("Python para Iniciantes")
livro.adicionar_capitulo("Introdução à Programação")
livro.adicionar_capitulo("Estruturas de Controle")
livro.adicionar_capitulo("Funções e Módulos")
# Exibindo conteúdo do livro
livro.exibir_livro()

print("\n\tAGREGAÇÃO")
class Motor:
    def __init__(self, tipo):
        self.tipo = tipo

class Pneu:
    def __init__(self, marca):
        self.marca = marca

class Porta:
    def __init__(self, lado):
        self.lado = lado

class Carro:
    def __init__(self, modelo, motor, pneus, portas):
        self.modelo = modelo
        self.motor = motor # agregação
        self.pneus = pneus # lista de objetos Pneu
        self.portas = portas # lista de objetos Porta

    def exibir_info(self):
        print(f"Carro: {self.modelo}")
        print(f"Motor: {self.motor.tipo}")

        print("Pneus:")
        for pneu in self.pneus:
            print(f" - {pneu.marca}")

        print("Portas:")
        for porta in self.portas:
            print(f" - {porta.lado}")

# Criando as partes
motor_v8 = Motor("V8")
pneus = [Pneu("Michelin"), Pneu("Michelin"), Pneu("Michelin"), Pneu("Michelin")]
portas = [
 Porta("Dianteira esquerda"),
 Porta("Dianteira direita"),
 Porta("Traseira esquerda"),
 Porta("Traseira direita")
]

# Criando o carro com agregação
carro = Carro("Mustang GT", motor_v8, pneus, portas)
# Exibindo informações
carro.exibir_info()

print("\n\tDEPENDÊNCIA")
class EstradaDeFerro:
    def __init__(self, nome):
        self.nome = nome

    def verificar_trilho(self):
        print(f"Trilho da estrada '{self.nome}' verificado e seguro para a viagem.")

class Trem:
    def __init__(self, modelo):
        self.modelo = modelo

    def usar_estrada_de_ferro(self, ferrovia):
        print(f"Trem modelo {self.modelo} solicitando uso da estrada de ferro.")
        ferrovia.verificar_trilho() # Uso temporário (dependência)
        print(f"Trem modelo {self.modelo} autorizado a seguir viagem.")

# Criando objetos com inicialização
ferrovia = EstradaDeFerro("Linha Sul")
trem = Trem("Locomotiva 3000")
# O trem usa a estrada de ferro
trem.usar_estrada_de_ferro(ferrovia)
