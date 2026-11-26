################################################################
# Descrição: Transformar os elementos do vetor A em B.
# Parâmetros de entrada: 15 valores reais para o vetor A.
# Valores de saída: Vetor B com os valores transformados.
# Autor: [Yume Pêgo Torres Nascimento]
################################################################

A = []
B = []

for i in range(15):
    valor = float(input("Digite um valor: "))
    A.append(valor)

for i in range(15):
    if i % 2 == 0:
        B.append(A[i] / 2)
    else:
        B.append(A[i] * 1.5)

print("Vetor B:")

for valor in B:
    print(valor)