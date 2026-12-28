#Dicionário de contatos com FUNÇÕES
contatos = {
 "Ana": "9999-1111",
 "Bruno": "8888-2222",
 "Carla": "7777-3333"
}
#Função para exibir contatos
def exibir_contatos(contatos):
    print("Lista de contatos:")
    for nome, telefone in contatos.items():
        print(f"\t{nome}: {telefone}")
    print()

#Exibir os contatos:
exibir_contatos(contatos)

#Adicionando um novo contato
nome_novo = "Daniel"
telefone_novo = "6666-4444"

if nome_novo in contatos:
    print(f"Contato {nome_novo} já existe. Atualizando telefone.")
else:
    print(f"Adicionando contato {nome_novo}." + str("\n"))
    contatos[nome_novo] = telefone_novo

#Atualizando um contato existente
nome_update = "Ana"
telefone_update = "9999-0000"

if nome_update in contatos:
    print(f"Atualizando telefone do contato {nome_update}.")
    contatos[nome_update] = telefone_update
else:
    print(f"Contato {nome_update} não encontrado para atualizar.")
print()

print("Contatos após adição e atualização:")
exibir_contatos(contatos)

#Removendo um contato:
nome_remover = "Bruno"
if nome_remover in contatos:
    contatos.pop(nome_remover)
    print(f"Contato {nome_remover} removido.")
else:
    print(f"Contato {nome_remover} não encontrado para remoção.")
print()

print("Contatos após a remoção: ")
exibir_contatos(contatos)

#Remover 2° contato, sabendo que ele não existe mais, para mostrar a mensagem de contato não encontrado:
nome_remover2 = "Elisa"
if nome_remover2 in contatos:
   contatos.pop(nome_remover2)
   print(f"Contato {nome_remover2} removido.")
else:
    print(f"Contato {nome_remover2} não encontrado para remoção.")
print()

#Exibir contatos finais:
print("Contatos finais:")
exibir_contatos(contatos)