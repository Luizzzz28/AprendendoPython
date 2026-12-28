'''
■ Crie um sistema para gerenciar contas de uma biblioteca.
Implemente uma classe Livro, com atributos como título, autor e um identificador único (ID), sendo que
todos devem ser privados. A classe deve conter um construtor para inicializar os dados e métodos públicos
para acessar (get) e modificar (set) os atributos, respeitando o encapsulamento.
Em seguida, crie uma classe Usuario, com atributos como nome, número de matrícula (privado) e uma
lista de livros emprestados. Adicione métodos públicos para realizar empréstimos e devoluções de
livros, garantindo que a matrícula seja acessada e modificada apenas por métodos da própria classe.
'''

# ============================================================
# Sistema simples para gerenciar empréstimos de livros
# Conceitos trabalhados:
# - Classe
# - Objeto
# - Atributos privados
# - Construtor
# - Métodos públicos
# - Getters e Setters
# - Encapsulamento
# ============================================================


# Classe Livro
# Representa um livro da biblioteca.
class Livro:

    # Construtor da classe Livro.
    # O método __init__ é executado automaticamente
    # quando um novo objeto Livro é criado.
    def __init__(self, titulo, autor, id_livro):
        # Os atributos abaixo são privados porque começam com dois underlines.
        # Isso indica que eles não devem ser acessados diretamente fora da classe.
        self.__titulo = titulo
        self.__autor = autor
        self.__id_livro = id_livro

    # Método get para acessar o título do livro.
    def get_titulo(self):
        return self.__titulo

    # Método set para modificar o título do livro.
    def set_titulo(self, novo_titulo):
        if novo_titulo != "":
            self.__titulo = novo_titulo
        else:
            print("Erro: o título não pode ser vazio.")

    # Método get para acessar o autor do livro.
    def get_autor(self):
        return self.__autor

    # Método set para modificar o autor do livro.
    def set_autor(self, novo_autor):
        if novo_autor != "":
            self.__autor = novo_autor
        else:
            print("Erro: o autor não pode ser vazio.")

    # Método get para acessar o ID do livro.
    def get_id_livro(self):
        return self.__id_livro

    # Método set para modificar o ID do livro.
    def set_id_livro(self, novo_id):
        if novo_id > 0:
            self.__id_livro = novo_id
        else:
            print("Erro: o ID do livro deve ser maior que zero.")

    # Método público para exibir os dados do livro.
    def exibir_dados(self):
        print(f"ID: {self.__id_livro}")
        print(f"Título: {self.__titulo}")
        print(f"Autor: {self.__autor}")


# Classe Usuario
# Representa uma pessoa que pode pegar livros emprestados.
class Usuario:

    # Construtor da classe Usuario.
    def __init__(self, nome, matricula):
        # Nome do usuário.
        # Neste exemplo, deixamos o nome como atributo comum.
        self.nome = nome

        # Matrícula privada.
        # Ela só deve ser acessada ou modificada por métodos da própria classe.
        self.__matricula = matricula

        # Lista que armazenará os livros emprestados pelo usuário.
        self.livros_emprestados = []

    # Método get para acessar a matrícula.
    def get_matricula(self):
        return self.__matricula

    # Método set para modificar a matrícula.
    def set_matricula(self, nova_matricula):
        if nova_matricula != "":
            self.__matricula = nova_matricula
        else:
            print("Erro: a matrícula não pode ser vazia.")

    # Método para realizar empréstimo de um livro.
    def emprestar_livro(self, livro):
        # Verifica se o livro já está na lista de livros emprestados.
        if livro in self.livros_emprestados:
            print(f"O livro '{livro.get_titulo()}' já está emprestado para este usuário.")
        else:
            self.livros_emprestados.append(livro)
            print(f"Livro '{livro.get_titulo()}' emprestado com sucesso para {self.nome}.")

    # Método para devolver um livro.
    def devolver_livro(self, livro):
        # Verifica se o livro está na lista antes de tentar remover.
        if livro in self.livros_emprestados:
            self.livros_emprestados.remove(livro)
            print(f"Livro '{livro.get_titulo()}' devolvido com sucesso por {self.nome}.")
        else:
            print(f"O livro '{livro.get_titulo()}' não está emprestado para este usuário.")

    # Método para listar todos os livros emprestados pelo usuário.
    def listar_livros_emprestados(self):
        print(f"\nLivros emprestados por {self.nome}:")
        print(f"Matrícula: {self.__matricula}")

        if len(self.livros_emprestados) == 0:
            print("Nenhum livro emprestado.")
        else:
            for livro in self.livros_emprestados:
                print(f"- {livro.get_titulo()} | Autor: {livro.get_autor()} | ID: {livro.get_id_livro()}")


# ============================================================
# Programa principal
# Aqui criamos objetos a partir das classes Livro e Usuario.
# ============================================================

# Criando objetos da classe Livro.
livro1 = Livro("Python para Iniciantes", "João Silva", 1)
livro2 = Livro("Orientação a Objetos em Python", "Maria Souza", 2)
livro3 = Livro("Algoritmos e Lógica de Programação", "Carlos Lima", 3)

# Criando um objeto da classe Usuario.
usuario1 = Usuario("Ana Clara", "2026001")

# Exibindo os dados de um livro.
print("Dados do livro:")
livro1.exibir_dados()

# Acessando a matrícula pelo método get.
print("\nDados do usuário:")
print(f"Nome: {usuario1.nome}")
print(f"Matrícula: {usuario1.get_matricula()}")

# Realizando empréstimos.
print("\nEmpréstimos:")
usuario1.emprestar_livro(livro1)
usuario1.emprestar_livro(livro2)

# Tentando emprestar o mesmo livro novamente.
usuario1.emprestar_livro(livro1)

# Listando os livros emprestados.
usuario1.listar_livros_emprestados()

# Devolvendo um livro.
print("\nDevolução:")
usuario1.devolver_livro(livro1)

# Listando novamente após a devolução.
usuario1.listar_livros_emprestados()

# Alterando dados usando setters.
print("\nAlterando dados com setters:")
livro3.set_titulo("Lógica de Programação com Python")
usuario1.set_matricula("2026002")

print(f"Novo título do livro 3: {livro3.get_titulo()}")
print(f"Nova matrícula do usuário: {usuario1.get_matricula()}")

# Tentativa de acesso direto a atributo privado.
# A linha abaixo geraria erro, pois __matricula é privada.
# print(usuario1.__matricula)

# A forma correta é usar o método público:
print(f"Acesso correto à matrícula: {usuario1.get_matricula()}")