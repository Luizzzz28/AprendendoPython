# Criando um dicionário com chaves e valores
pessoa = {
 "nome": "Ana",
 "idade": 25,
 "cidade": "São Paulo"
}
print(f"Dados da pessoa: {pessoa}")

#Acessando um valor:
print(pessoa["nome"]) # Ana
print(pessoa.get("idade")) # 25

#Adicionar ou modificar elementos:
pessoa["email"] = "ana@example.com" # adiciona novo par chave-valor
pessoa["idade"] = 26 # modifica o valor da chave 'idade'

print(f"Dados atualizados da pessoa: {pessoa}") # {'nome': 'Ana', 'idade': 26, 'cidade': 'São Paulo', 'email': '

#Remover elementos --> del() ou pop():
del pessoa["cidade"] # remove a chave 'cidade' e seu valor associado
email = pessoa.pop("email") # remove e retorna o valor associado a 'email'

print("Dados após remoção: " + str(pessoa) + str("\n")) # {'nome': 'Ana', 'idade': 26}

#Iterar sobre dicionários:
for chave, valor in pessoa.items():
 print(f"{chave}: {valor}")