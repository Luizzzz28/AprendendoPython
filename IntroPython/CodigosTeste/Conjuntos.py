#Criando um conjunto
meu_conjunto = {1, 2, 3, 4, 5}
print(meu_conjunto)

#Adicionando elementos a um conjunto
meu_conjunto.add(6)
print(meu_conjunto)

#Removendo elementos de um conjunto
meu_conjunto.remove(3)
print(meu_conjunto) # --> meu_conjunto {1, 2, 4, 5, 6}

#Verificando se um elemento está em um conjunto - ex: 4
print(f"\n4 está: --> {4 in meu_conjunto}\n")

#Operações de conjuntos
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}
print("União:", A | B) # {1, 2, 3, 4, 5, 6}
print("Interseção:", A & B) # {3, 4}
print("Diferença A - B:", A - B) # {1, 2}
print("Diferença B - A:", B - A) # {5, 6}
print("\n")

#Exemplo prático: alunos de dois cursos
curso_python = ["Ana", "Bruno", "Carla", "Daniel"]
curso_java = ["Bruno", "Elisa", "Carla", "Fernando"]

# Convertendo listas em conjuntos para operações de conjuntos
set_python = set(curso_python)
set_java = set(curso_java)

# Alunos que estão em ambos os cursos (interseção)
alunos_ambos = set_python & set_java

# Alunos que estão em pelo menos um dos cursos (união)
alunos_todos = set_python | set_java

# Alunos que estão apenas em Python (diferença)
apenas_python = set_python - set_java

# Alunos que estão apenas em Java (diferença)
apenas_java = set_java - set_python

print("Alunos e seus Cursos:\n")
print("Alunos do Python: " + str(curso_python))
print("Alunos do Java: " + str(curso_java) + "\n")
print("Alunos em ambos os cursos:", alunos_ambos)
print("Alunos em pelo menos um dos cursos:", alunos_todos)
print("Alunos apenas no curso de Python:", apenas_python)
print("Alunos apenas no curso de Java:", apenas_java)