'''
Faça um programa que peça o tamanho de um arquivo para
download (em MB) e a velocidade de um link de Internet (em
Mbps), calcule e informe o tempo aproximado de download do
arquivo usando este link (em minutos).
'''

#Informar tamanho de um arquivo (em MB) e velocidade de Internet (em Mbps):
tamanho_mb = float(input("Informe o tamanho do arquivo (em MB): "))
velocidade_mbps = float(input("Informe a velocidade da internet (em Mbps): "))

    #Processamento e Calculo:

# Conversão de MB para megabits
tamanho_megabits = tamanho_mb / 8

# Cálculo do tempo em segundos
tempo_segundos = tamanho_megabits / velocidade_mbps

# Conversão para minutos
tempo_minutos = tempo_segundos / 60

# Exibição do resultado
print(f"\nTempo aproximado de download: {tempo_minutos:.2f} minutos")