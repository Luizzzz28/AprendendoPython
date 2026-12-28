'''
1. Cadastro e Cálculo de Média (1,11).
Enunciado:
Crie um algoritmo que:
 Solicite o nome de um aluno e duas notas (de 0 a 10);
 Calcule a média aritmética;
 Mostre o nome do aluno e a situação: "Aprovado" (média ≥ 7), "Recuperação"
(entre 5 e 7) ou "Reprovado" (média < 5).
Objetivo: trabalhar entrada, saída, cálculo, decisão condicional.
'''

nome_aluno = input("Informe o nome do aluno: ")
nota1 = float(input("Informe a 1° nota de 0 a 10: "))
nota2 = float(input("Informe a 2° nota de 0 a 10: "))

media = (nota1 + nota2) / 2

if media >= 7:
    print(f"\nAluno: {nome_aluno}")
    print(f"Média: {media:.2f}")
    print(f"Situação: Aprovado")

elif 5 <= media <= 7:
    print(f"\nAluno: {nome_aluno}")
    print(f"Média: {media:.2f}")
    print(f"Situação: Recuperação")

else:
    print(f"\nAluno: {nome_aluno}")
    print(f"Média: {media:.2f}")
    print(f"Situação: Reprovado")