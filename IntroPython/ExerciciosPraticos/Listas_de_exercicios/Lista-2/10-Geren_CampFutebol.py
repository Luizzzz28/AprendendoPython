'''
10. Você foi contratado para desenvolver um sistema simples
para gerenciar um campeonato de futebol. O sistema deve
usar um dicionário onde as chaves são os nomes dos times e
os valores são os pontos conquistados. O programa deve
apresentar o seguinte menu:

1. Adicionar time: permite cadastrar um novo time com 0
pontos iniciais.

2. Registrar resultado de partida: o usuário informa os nomes
de dois times e o resultado da partida (quantidade de gols de
cada time). O programa atualiza os pontos dos times: 3
pontos para o vencedor, 1 ponto para empate, 0 para o
perdedor.

3. Mostrar classificação: exibe a lista dos times e seus
pontos, ordenada do maior para o menor número de pontos.

4. Remover time: permite remover um time da competição.

5. Sair

O programa deve funcionar em loop até o usuário escolher
sair. 
Utilizar função.
'''

# Funções a utilizar

# 1. Adicionar time
def adicionar_time(campeonato):
    print("\n\t=== ADICIONAR TIME ===")
    # Informar o nome do time a ser adicionado
    time = input("\nDigite o nome do time a ser adicionado: ").strip().lower()

    if time in campeonato:
        print(f"\nO time '{time}' já está cadastrado. Informe outro diferente")

    elif not time:
        print("\nO nome do time não pode ficar vazio.")
        print("Nenhum time informado")

    else:
        campeonato[time] = 0
        print(f"\nTime '{time}' adicionado com sucesso!")

    print("\n\t=== OPERAÇÃO ENCERRADA ===")

# 2. Registrar resultados de partida
def registrar_partida(campeonato):
    print("\n\t=== REGISTRAR RESULTADOS DE PARTIDA ===")
    # Verificar se existe algum time cadastrado
    if not campeonato:
        print("\nNenhum time cadastrado ainda.")
        print("\n\t=== OPERAÇÃO ENCERRADA ===")
        return

    # Informar os times e os gols obtidos
    time1 = input("\nDigite o nome do primeiro time: ").strip().lower()
    time2 = input("Digite o nome do segundo time: ").strip().lower()

    if not time1 or not time2:
        print("\nNenhum dos times informado")
        print("\n\t=== OPERAÇÃO ENCERRADA ===")
        return

    if time1 not in campeonato:
        print(f"\nO time '{time1}' não está cadastrado.")
        print("\n\t=== OPERAÇÃO ENCERRADA ===")
        return
    
    if time2 not in campeonato:
        print(f"\nO time '{time2}' não está cadastrado.")
        print("\n\t=== OPERAÇÃO ENCERRADA ===")
        return
    
    if time1 == time2:
        print("\nOs dois times informados devem ser diferentes.")
        print("\n\t=== OPERAÇÃO ENCERRADA ===")
        return

    print("\n\tGOLS de partida:")
    try:
        gols1 = int(input("Digite a quantidade de gols do primeiro time: ").strip())
        gols2 = int(input("Digite a quantidade de gols do segundo time: ").strip())

    except ValueError:
        print("\nQuantidade de gols inválida. Use apenas números inteiros.")
        print("\n\t=== OPERAÇÃO ENCERRADA ===")
        return

    if gols1 < 0 or gols2 < 0:
        print("\nA quantidade de gols não pode ser negativa.")
        print("\n\t=== OPERAÇÃO ENCERRADA ===")
        return

    if gols1 > gols2:
        campeonato[time1] += 3
        print(f"\nVitória do time '{time1}'! 3 pontos adicionados.")
    elif gols2 > gols1:
        campeonato[time2] += 3
        print(f"\nVitória do time '{time2}'! 3 pontos adicionados.")
    else:
        campeonato[time1] += 1
        campeonato[time2] += 1
        print("\nEmpate! Cada time recebeu 1 ponto.")

    print("\n\t=== OPERAÇÃO ENCERRADA ===")

# 3. Mostrar classificação
def mostrar_classificacao(campeonato):
    print("\n\t=== CLASSIFICAÇÃO ===")
    # Verificar se existe algum time cadastrado
    if not campeonato:
        print("\nNenhum time cadastrado ainda.")
        print("\n\t=== OPERAÇÃO ENCERRADA ===")
        return

    classificacao = sorted(campeonato.items(), key=lambda item: item[1], reverse=True)
    print()
    for posicao, (time, pontos) in enumerate(classificacao, start=1):
        print(f"{posicao}° {time.title()} - {pontos} ponto(s)")

    print("\n\t=== OPERAÇÃO ENCERRADA ===")


# 4. Remover time
def remover_time(campeonato):
    print("\n\t=== REMOVER TIME ===")
    # Verificar se existe algum time cadastrado
    if not campeonato:
        print("\nNenhum time cadastrado ainda.")
        print("\n\t=== OPERAÇÃO ENCERRADA ===")
        return

    time = input("\nDigite o nome do time a ser removido: ").strip().lower()
    if time not in campeonato:
        print(f"\nO time '{time}' não está cadastrado.")
        print("\n\t=== OPERAÇÃO ENCERRADA ===")
        return

    print(f"\nTime encontrado: '{time}' - {campeonato[time]} ponto(s)")

    # Confirmar remoção
    confirmacao = input(f"\nTem certeza que deseja remover o time '{time}'? (s/n): ").strip().lower()
    if confirmacao == 's' or confirmacao == 'sim': #Para confirmar remoção de dados
        del campeonato[time]
        print(f"\nTime '{time}' removido com sucesso!")
        print("\n\t=== OPERAÇÃO ENCERRADA ===")

    else:
        print("\n\t=== REMOÇÃO CANCELADA ===")
        print("Nenhum time removido.")
        print("=== VOLTANDO ... ===")
        return

def menu():
    campeonato = {}

    while True:
        print("\n======== CAMPEONATO DE FUTEBOL ========")
        print("\t1. Adicionar time")
        print("\t2. Registrar resultado de partida")
        print("\t3. Mostrar classificação")
        print("\t4. Remover time")
        print("\t5. Sair")

        opcao = input("\nEscolha uma opção: ").strip()

        # Opção 1. Adicionar time
        if opcao == "1":
            adicionar_time(campeonato)

        # Opção 2. Registrar partida
        elif opcao == "2":
            registrar_partida(campeonato)

        # Opção 3. Mostrar classificação
        elif opcao == "3":
            mostrar_classificacao(campeonato)

        # Opção 4. Remover time
        elif opcao == "4":
            remover_time(campeonato)

        # Opção 5. Sair
        elif opcao == "5":
            print("\n\t!!!FINALIZANDO PROGRAMA !!!")
            print("Obrigado por utilizar o programa. Até logo!\n")
            break

        # Opção inválida
        else:
            print("\nOpção inválida. Escolha uma opção de acordo com o menu.")

if __name__ == "__main__":
    menu()
