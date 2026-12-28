'''
■ Implemente um sistema orientado a objetos em Python para representar uma biblioteca com as classes 
Biblioteca, Livro, Autor e Usuário, aplicando os conceitos de associação, agregação, composição e 
dependência.

A classe Autor deve armazenar nome e nacionalidade;
a classe Livro deve conter título, ano e uma referência a um Autor (agregação).

A Biblioteca deve possuir um nome e ser responsável por criar e armazenar os 
livros internamente (composição).

A classe Usuario deve conter o nome e manter uma referência à Biblioteca à qual está associado 
(associação), além de possuir um método para pegar um livro emprestado, usando temporariamente o 
livro sem armazená-lo (dependência).
'''

# Sistema de Biblioteca com Orientação a Objetos
# Conceitos aplicados:
# - Agregação: Livro possui referência a um Autor
# - Composição: Biblioteca cria e armazena seus próprios livros
# - Associação: Usuario está associado a uma Biblioteca
# - Dependência: Usuario usa temporariamente um Livro ao pegá-lo emprestado


# Classe Autor
# Representa o autor de um livro.
# Um autor pode existir independentemente de um livro.
class Autor:
    def __init__(self, nome, nacionalidade):
        self.nome = nome
        self.nacionalidade = nacionalidade

    def exibir_autor(self):
        return f"{self.nome} ({self.nacionalidade})"


# Classe Livro
# Representa um livro da biblioteca.
# O livro recebe um objeto Autor.
# Isso caracteriza agregação, pois o Autor existe fora do Livro.
class Livro:
    def __init__(self, titulo, ano, autor):
        self.titulo = titulo
        self.ano = ano
        self.autor = autor
        self.disponivel = True

    def exibir_info(self):
        status = "Disponível" if self.disponivel else "Emprestado"
        print(f"Título: {self.titulo}")
        print(f"Ano: {self.ano}")
        print(f"Autor: {self.autor.exibir_autor()}")
        print(f"Status: {status}")
        print("-" * 40)


# Classe Biblioteca
# Representa a biblioteca.
# Ela é responsável por criar e armazenar os livros internamente.
# Isso caracteriza composição.
class Biblioteca:
    def __init__(self, nome):
        self.nome = nome
        self.livros = []

    def adicionar_livro(self, titulo, ano, autor):
        # A própria biblioteca cria o objeto Livro.
        # Por isso, temos composição entre Biblioteca e Livro.
        livro = Livro(titulo, ano, autor)
        self.livros.append(livro)
        print(f"Livro '{titulo}' adicionado à biblioteca.")

    def listar_livros(self):
        print(f"\nLivros da Biblioteca {self.nome}")
        print("=" * 40)

        if len(self.livros) == 0:
            print("Nenhum livro cadastrado.")
        else:
            for livro in self.livros:
                livro.exibir_info()

    def buscar_livro(self, titulo):
        for livro in self.livros:
            if livro.titulo.lower() == titulo.lower():
                return livro
        return None


# Classe Usuario
# Representa um usuário da biblioteca.
# O usuário mantém uma referência à biblioteca.
# Isso caracteriza associação.
class Usuario:
    def __init__(self, nome, biblioteca):
        self.nome = nome
        self.biblioteca = biblioteca

    def pegar_livro_emprestado(self, livro):
        # O usuário usa o objeto livro apenas temporariamente neste método.
        # Ele não armazena o livro em uma lista própria.
        # Isso caracteriza dependência.

        if livro is None:
            print("Livro não encontrado.")
        elif livro.disponivel:
            livro.disponivel = False
            print(f"{self.nome} pegou emprestado o livro '{livro.titulo}'.")
        else:
            print(f"O livro '{livro.titulo}' já está emprestado.")


# Programa principal

# Criando autores
autor1 = Autor("Machado de Assis", "Brasileiro")
autor2 = Autor("Clarice Lispector", "Brasileira")
autor3 = Autor("George Orwell", "Britânico")

# Criando a biblioteca
biblioteca = Biblioteca("Biblioteca Central")

# Adicionando livros à biblioteca
# A biblioteca cria os objetos Livro internamente.
biblioteca.adicionar_livro("Dom Casmurro", 1899, autor1)
biblioteca.adicionar_livro("A Hora da Estrela", 1977, autor2)
biblioteca.adicionar_livro("1984", 1949, autor3)

# Criando usuário associado à biblioteca
usuario = Usuario("João", biblioteca)

# Listando livros disponíveis
biblioteca.listar_livros()

# Usuário pegando livro emprestado
livro_escolhido = biblioteca.buscar_livro("1984")
usuario.pegar_livro_emprestado(livro_escolhido)

# Listando novamente para verificar alteração no status
biblioteca.listar_livros()