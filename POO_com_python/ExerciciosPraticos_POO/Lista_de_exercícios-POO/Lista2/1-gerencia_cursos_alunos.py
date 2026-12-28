'''
1. Implemente um sistema de gerenciamento de cursos e alunos em Python, utilizando orientação a objetos. 
O sistema deve funcionar por meio de um menu interativo e permitir as seguintes operações:
Listar todos os alunos cadastrados.
Listar todos os cursos cadastrados.
Matricular um aluno em um curso.
Exibir em quais cursos um aluno está matriculado.
Encerrar o programa.

Os alunos e cursos já devem estar previamente cadastrados no início do programa. O usuário poderá escolher
as opções pelo menu, realizar matrículas e consultar as informações desejadas. Cada aluno pode se matricular
em vários cursos, e cada curso pode ter vários alunos.

Requisitos:
    Classes: Curso e Aluno

    Atributos:
        Curso: nome (string), alunos (lista de objetos Aluno)
        Aluno: nome (string), cursos (lista de objetos Curso)

    Métodos:
        Curso: adicionar_aluno(aluno), __str__()
        Aluno: matricular(curso), __str__()
'''

#Criando classe Aluno e seus métodos:
class Aluno:
    def __init__(self, nome):
        self.nome = nome # Armazena o nome do aluno. 'self.nome' é um atributo do objeto.
        self.cursos = [] # Cria uma lista vazia que guardará os cursos em que esse aluno está matriculado.

    #Método para permitir que o aluno matricule em um curso:
    def matricular(self, curso):
        # Verifica se o curso ainda não está na lista de cursos do aluno:
        if curso not in self.cursos:
            self.cursos.append(curso) #Adiciona o curso à lista do aluno.
            curso.adicionar_aluno(self) #Adiciona o aluno na lista de alunos do curso (relação bidirecional).

    #Método para definir como o aluno será exibido:
    def __str__(self):
        # Cria uma string com os nomes dos cursos usando list comprehension e o método join()
        # [curso.nome for curso in self.cursos] → cria uma lista com os nomes dos cursos
        # ', '.join(lista) → junta os elementos da lista em uma única string, separados por vírgula
        cursos_nomes = ', '.join([curso.nome for curso in self.cursos]) if self.cursos else "Nenhum"
        return f"Aluno: {self.nome} | Cursos: {cursos_nomes}"
        # f-string → permite incorporar variáveis dentro de uma string com {variavel}
        # Exemplo: f"Olá {nome}" vira "Olá Ana" se nome = "Ana"

#Criando classe Curso e seu métodos:
class Curso:
    def __init__(self, nome):
        self.nome = nome #Nome do curso
        self.alunos = [] #Lista que armazenará os objetos da classe Alunos matriculados

    #Método para adicionar um aluno no curso específico:
    def adicionar_aluno(self, aluno):
        #Verificar se o aluno ainda não está matriculado
        if aluno not in self.alunos:
            self.alunos.append(aluno)

    def __str__(self):
        alunos_nomes = ', '.join([aluno.nome for aluno in self.alunos]) if self.alunos else "Nenhum"
        return f"Curso: {self.nome} | Alunos: {alunos_nomes}"

#Função que mostra menu:
def menu():
    print("\n== OPERAÇÕES DO MENU ==")
    print(" 1 - Listar alunos")
    print(" 2 - Listar cursos")
    print(" 3 - Matricular aluno em curso")
    print(" 4 - Ver cursos de um aluno")
    print(" 5 - Cadastrar novo aluno")
    print(" 6 - Cadastrar novo curso")
    print(" 7 - Sair")


# Bloco principal do programa. Só será executado se o arquivo for rodado diretamente.
if __name__ == "__main__": # forma de dizer "execute o que está aqui apenas se o script for o principal".

    #Criando lista de objetos da classe Curso:
    cursos = [
        Curso("Python"),
        Curso("Java"),
        Curso("HTML")
    ]

    #Criando lista de objetos da classe Aluno:
    alunos = [
        Aluno("Fernando"),
        Aluno("Ayrton"),
        Aluno("Sarah")
    ]

#Mostrar Menu e escolher opção do menu para o usuário, até o usuário escolher sair:
while True:
    menu()
    opcao = input("\nO que gostaria de fazer: ")

    #Opção 1 - Listar alunos:
    if opcao == "1":
        print("\n\t=== LISTAR ALUNOS ===")
        print("Alunos cadastrados:")
        for i, aluno in enumerate(alunos, start = 1):
            print(f" {i}. {aluno.nome}")

        print("\n\tOPERAÇÃO ENCERRADA.")

    #Opção 2 - Listar cursos:
    elif opcao == "2":
        print("\n\t=== LISTAR CURSOS ===")
        print("Cursos disponíveis:")
        for i, curso in enumerate(cursos, start = 1):
            print(f" {i}. {curso.nome}")

        print("\n\tOPERAÇÃO ENCERRADA.")

    #Opção 3 - Matricular aluno em curso:
    elif opcao == "3":
        print("\n\t=== MATRICULAR ALUNO EM UM CURSO ===")
        print("Alunos diponíveis para matrícula:")
        for i, aluno in enumerate(alunos, start = 1):
            print(f" {i}. {aluno.nome}")

        #Escolher o número do aluno:    
        aluno_idx = int(input("\nEscolha o número do aluno: ")) - 1

        print("\nCursos disponíveis:")
        for i, curso in enumerate(cursos, start = 1):
            print(f" {i}. {curso.nome}")

        #Escolher o número do curso:
        curso_idx = int(input("\nEscolha o número do curso: ")) - 1

        # Verifica se os índices (número) digitados estão dentro dos limites da lista
        if 0 <= aluno_idx < len(alunos) and 0 <= curso_idx < len(cursos):
            alunos[aluno_idx].matricular(cursos[curso_idx])
            print(f"\nAluno {alunos[aluno_idx].nome} matriculado em {cursos[curso_idx].nome}!")
        else:
            print("Opção inválida, digite o número do aluno e do curso correspondente.")

        print("\n\tOPERAÇÃO ENCERRADA.")

    #Opção 4 - Ver cursos de um aluno:
    elif opcao == "4":
        print("\n\t=== VER CURSOS DE UM ALUNO ===")
        print("Alunos:")
        for i, aluno in enumerate(alunos, start = 1):
            print(f"{i} - {aluno.nome}")

        aluno_idx = int(input("\nEscolha o número do aluno: ")) - 1

        if 0 <= aluno_idx < len(alunos):
            print(f"Aluno de N° {aluno_idx + 1}: {alunos[aluno_idx].nome}")
            print("\n", alunos[aluno_idx])  # Imprime a representação completa do aluno
        else:
            print("Opção inválida, digite o número do aluno correspondente.")

        print("\n\tOPERAÇÃO ENCERRADA.")

    #Opção 5 - Cadastrar novo aluno:
    elif opcao == "5":
        print("\n\t=== CADASTRAR NOVO ALUNO ===")
        nome = input("\nInforme o nome do aluno novo: ")

        #Verificar se algo foi digitado:
        if not nome:
            print("Nenhum aluno cadastrado, informe o nome do aluno.")

        else:
            alunos.append(Aluno(nome))
            print(f"Aluno '{nome}' está cadastrado com sucesso!")

        print("\n\tOPERAÇÃO ENCERRADA.")

    #Opção 6 - Cadastrar novo curso:
    elif opcao == "6":
        print("\n\t=== CADASTRAR NOVO CURSO ===")
        nome = input("\nInforme o nome do novo curso: ") .upper()

        #Verificar se algo foi digitado:
        if not nome:
            print("Nenhum curso cadastrado, informe o nome do curso.")

        else:
            cursos.append(Curso(nome)) # Cria novo objeto Curso e adiciona à lista
            print(f"Curso '{nome}' cadastrado com sucesso!")

        print("\n\tOPERAÇÃO ENCERRADA.")

    #Opção 7 - Sair:
    elif opcao == "7":
        print("\n\t=== SAINDO DO PROGRAMA ... ===")
        print("Tenha um bom dia pela frente camarada!!!")
        break

    #Opção Inválida:
    else:
        print("Opção inválida, digite o número correspondente do menu.")
