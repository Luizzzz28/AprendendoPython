'''
1. Elabore um programa em Python orientado a objetos que leia um número n 
(o número de termos de uma progressão aritmética), a1 (o primeiro termo da progressão) e r (razão) e
escreva todos os termos dessa progressão, bem como a soma dos elementos 
(Fórmulas da P.A.: an = a1 + r x (n – 1) e S = n * (a1 + an) / 2).
'''

#Criar classe PA (Progressão Aritmética) e seus atributos (a1, r, n)
class ProgressaoAritmetica:
    def __init__(self, a1, r, n):
        self.a1 = a1  # primeiro termo
        self.r = r    # razão
        self.n = n    # número de termos

    def calcular_termo(self, k):
        #Calcular usando a fórmula: an = a1 + r * (n - 1) e retornar
        return self.a1 + self.r * (k - 1)

    def listar_termos(self):
        #Listar todos os termos da PA:
        termos = []
        for i in range(1, self.n + 1):
            termos.append(self.calcular_termo(i))
        return termos

    def soma(self):
        #Somar todos os termos da PA usando a Fórmula: S = n * (a1 + an) / 2 e retornar
        an = self.calcular_termo(self.n)
        return self.n * (self.a1 + an) / 2

# Programa Principal
if __name__ == "__main__":
    print("=== PROGRESSÃO ARITMÉTICA ===")
    a1 = float(input("Digite o primeiro termo (a1): "))
    r = float(input("Digite a razão (r): "))
    n = int(input("Digite o número de termos (n): "))

    pa = ProgressaoAritmetica(a1, r, n)

    # Listando os termos
    termos = pa.listar_termos()
    print("\nTermos da Progressão Aritmética:")
    print(termos)

    # Mostrando a soma
    print(f"\nSoma dos {n} termos: {pa.soma()}")
