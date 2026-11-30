################################################################
# Descrição: Transformar os elementos do vetor A em B.
# Parâmetros de entrada: 15 valores reais para o vetor A.
# Valores de saída: Elementos do vetor B: 1.5;1.0;4.5;2.0;7.5;3.0;10.5;4.0;13.5;5.0;16.5;6.0;19.5;7.0;22.5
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
