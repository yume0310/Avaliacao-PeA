################################################################
# Descrição: Criar vetor B com o somatorio de 1 ate cada valor de A.
# Parâmetros de entrada: 20 valores inteiros para o vetor A = 5
# Valores de saída: Elementos do vetor B: 15;15;15;15;15;15;15;15;15;15;15;15;15;15;15;15;15;15;15;15
# Autor: [Yume Pêgo Torres Nascimento]
################################################################

A = []
B = []

for i in range(20):
    valor = int(input("Digite um valor inteiro: "))
    A.append(valor)

for valor in A:
    soma = 0

    for numero in range(1, valor + 1):
        soma = soma + numero

    B.append(soma)

print("Vetor B:")

for valor in B:
    print(valor)
