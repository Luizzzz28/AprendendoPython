'''
9. Uma livraria quer controlar seu estoque usando um dicionário
onde as chaves são os títulos dos livros e os valores são a
quantidade disponível em estoque. Implemente um programa
com as seguintes funcionalidades:

1. Adicionar um livro ao estoque: o usuário informa o título e a
quantidade (se o livro já existir, some a quantidade nova à
existente).

2. Remover unidades de um livro: o usuário informa o título e
a quantidade a remover; o programa deve atualizar o estoque
e avisar se o estoque ficar zerado ou se o livro não existir.

3. Consultar quantidade de um livro: o usuário digita o título e
o programa mostra a quantidade disponível ou informa que o
livro não está no estoque.

4. Mostrar todos os livros com suas quantidades ordenados
alfabeticamente.

5. Sair

O programa deve repetir o menu até que o usuário escolha
sair.
Utilizar função.
'''

# Funções a utilizar

# 1. Adicionar um livro ao estoque
def adicionar_livro(estoque):
    print("\n\t!!! ADICIONAR LIVRO AO ESTOQUE !!!")
    # Informar título e quantidade do livro a adicionar
    titulo = input("\nDigite o título do livro: ").strip().lower()
    quantidade = int(input("Digite a quantidade a adicionar: "))

    if titulo in estoque:
        # Se o livro já existe, somar a quantidade nova à existente
        estoque[titulo] += quantidade
        print(f"\nQuantidade atualizada. Novo estoque do livro '{titulo}': {estoque[titulo]}")
    else:
        # Adicionar o livro ao estoque com a quantidade informada
        estoque[titulo] = quantidade
        print(f"\nLivro '{titulo}' adicionado ao estoque com {quantidade} de unidades.")

    print("\n\t!!! OPERAÇÃO ENCERRADA !!!")

# 2. Remover unidades de um livro
def remover_unidades(estoque):
    print("\n\t!!! REMOVER UNIDADES DE UM LIVRO !!!")
    # Verificar se o estoque está vazio
    if not estoque:
        print("\nO estoque está vazio. Não há livros para remover.")
        print("\n\t!!! OPERAÇÃO ENCERRADA !!!")
        return
    # Informar título e quantidade do livro a remover
    titulo = input("\nDigite o título do livro: ").strip().lower()
    quantidade = int(input("Digite a quantidade a remover: "))

    if titulo in estoque:
        # Se a quantidade do livro não foi informada corretamente
        if quantidade <= 0:
            print("\nQuantidade inválida. A quantidade a remover deve ser maior que zero.")
            print("Nenhuma unidade do livro removida")
            return

        if estoque[titulo] >= quantidade:
            estoque[titulo] -= quantidade
            print(f"\nQuantidade removida. Novo estoque do livro '{titulo}': {estoque[titulo]}")
            if estoque[titulo] == 0:
                print(f"\nO livro '{titulo}' está zerado no estoque.")

        else:
            print(f"\nQuantidade insuficiente. O livro '{titulo}' tem apenas {estoque[titulo]} unidades.")
    else:
        print(f"\nO livro '{titulo}' não está no estoque.")

    print("\n\t!!! OPERAÇÃO ENCERRADA !!!")

# 3. Consultar quantidade de um livro
def consultar_quantidade(estoque):
    print("\n\t!!! CONSULTAR QUANTIDADE DE UM LIVRO !!!")
    # Verificar se o estoque está vazio
    if not estoque:
        print("\nO estoque está vazio. Não há livros para consultar.")
        print("\n\t!!! OPERAÇÃO ENCERRADA !!!")
        return
    
    # Informar título do livro a consultar
    titulo = input("\nDigite o título do livro: ").strip().lower()

    if titulo in estoque:
        print(f"\nQuantidade disponível do livro '{titulo}': {estoque[titulo]}")
    else:
        print(f"\nO livro '{titulo}' não está no estoque.")

    print("\n\t!!! OPERAÇÃO ENCERRADA !!!")

# 4. Mostrar todos os livros com suas quantidades ordenados alfabeticamente
def mostrar_livros_alfabetica(estoque):
    print("\n\t!!! MOSTRAR TODOS OS LIVROS ORDENADOS ALFABETICAMENTE !!!")
    # Verificar se o estoque está vazio
    if not estoque:
        print("\nO estoque está vazio. Não há livros para mostrar.")
        print("\n\t!!! OPERAÇÃO ENCERRADA !!!")
        return
    
    # Ordenar os livros alfabeticamente e mostrar com suas quantidades
    print("\nLivros disponíveis no estoque:")
    for titulo in sorted(estoque.keys()):
        print(f"\t• Livro: {titulo} | Quantidade: {estoque[titulo]} unidades")

    print("\n\t!!! OPERAÇÃO ENCERRADA !!!")

# Função principal
def menu():
    estoque = {}  # Dicionário para armazenar o estoque de livros

    while True:
        print("\n!!! MENU DA LIVRARIA !!!")
        print("\t1. Adicionar um livro ao estoque")
        print("\t2. Remover unidades de um livro")
        print("\t3. Consultar quantidade de um livro")
        print("\t4. Mostrar todos os livros com suas quantidades ordenados alfabeticamente")
        print("\t5. Sair")

        opcao = input("\nEscolha uma opção de acordo com o menu: ").strip()

        # Opção 1. Adicionar um livro ao estoque
        if opcao == '1':
            adicionar_livro(estoque)

        # Opção 2. Remover unidades de um livro
        elif opcao == '2':
            remover_unidades(estoque)

        # Opção 3. Consultar quantidade de um livro
        elif opcao == '3':
            consultar_quantidade(estoque)

        # Opção 4. Mostrar todos os livros com suas quantidades ordenados alfabeticamente
        elif opcao == '4':
            mostrar_livros_alfabetica(estoque)

        # Opção 5. Sair
        elif opcao == '5':
            print("\n\t!!!FINALIZANDO PROGRAMA !!!")
            print("Obrigado por utilizar o programa. Até logo!\n")
            break

        # Opção inválida
        else:
            print("\nOpção inválida. Por favor, escolha uma opção válida do menu.")

# Executar o programa
if __name__ == "__main__":
    menu()
