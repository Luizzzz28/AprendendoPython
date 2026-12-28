'''
5. Implemente uma classe Impressora com o método imprimir(Documento d), que recebe um objeto da classe
Documento e imprime suas informações na tela.

A classe Documento deve conter os atributos título e conteúdo. A classe Impressora apenas utiliza o 
documento, sem manter uma referência permanente a ele, caracterizando uma relação de dependência.

Desenvolva um programa com um menu interativo no console que permita criar vários documentos,
visualizar seu conteúdo por meio da impressora e encerrar o programa.
'''

#Criando classe Documento e seus atributos privados para ser utilizado da classe Impressora, utilizando getters e setters:
class Documento:
    def __init__(self, titulo, conteudo):
        self.__titulo = titulo      # atributo privado
        self.__conteudo = conteudo  # atributo privado

    # ==== Getters (métodos públicos para acesso seguro) ====
    def get_titulo(self):
        return self.__titulo

    def get_conteudo(self):
        return self.__conteudo

#Criando classe Impressora e seus métodos:
class Impressora:
    # Aqui está a relação de DEPENDÊNCIA:
    # O método imprimir RECEBE um objeto da classe Documento como parâmetro,
    # usa seus dados (get_titulo e get_conteudo) para mostrar na tela,
    # mas NÃO guarda esse objeto permanentemente.
    def imprimir(self, documento):
        print("\n=== IMPRESSÃO ===")
        print(f"Título: {documento.get_titulo()}")     # dependência: usa método de Documento
        print(f"Conteúdo: {documento.get_conteudo()}") # dependência: usa método de Documento
        print("=================")
# Impressora depende da classe Documento porque recebe um objeto dela.

# ================= PROGRAMA PRINCIPAL =================
if __name__ == "__main__":
    documentos = []       # lista para guardar objetos Documento
    impressora = Impressora()  # objeto Impressora

    while True:
        print("\n=== MENU ===")
        print("1. Criar novo documento")
        print("2. Listar documentos")
        print("3. Imprimir documento")
        print("4. Sair")

        opcao = input("\nEscolha uma opção: ")

    #Opção 1 - Criar novo documento:
        if opcao == "1":
            titulo = input("Digite o título do documento: ")
            conteudo = input("Digite o conteúdo do documento: ")
            doc = Documento(titulo, conteudo)  # cria objeto Documento
            documentos.append(doc)
            print("Documento criado com sucesso!")

    #Opção 2 - Listar documentos:
        elif opcao == "2":
            if not documentos: #Verificar se não tem nenhum documento disponível
                print("Nenhum documento criado ainda.")
            else:
                print("\n--- Documentos Criados ---")
                for i, doc in enumerate(documentos, 1):
                    print(f"{i}. {doc.get_titulo()}")

    #Opção 3 - Imprimir documento:
        elif opcao == "3":
            if not documentos: #Verificar se não tem nenhum documento disponível
                print("Nenhum documento disponível para impressão.")
            else:
                num = int(input("Digite o número do documento para imprimir: "))
                if 1 <= num <= len(documentos):
                    # Dependência acontece AQUI: passamos o Documento para a Impressora
                    impressora.imprimir(documentos[num - 1])
                    #impressora usa um Documento só no momento da impressão.
                else:
                    print("Número inválido!")

    #Opção 4 - Sair:
        elif opcao == "4":
            print("Encerrando o programa... Até logo!")
            break

    #Opção inválida:
        else:
            print("Opção inválida, tente novamente!")