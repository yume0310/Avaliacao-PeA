################################################################
# Descrição: Validar os vetores A e B e juntalos em C.
# Parâmetros de entrada: 12 valores para A= pares e 12 para B= ímpares.
# Valores de saída: 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 1, 2, 3, 4, 6, 7, 8, 9, 11, 12, 13, 14
# Autor: [Yume Pêgo Torres Nascimento]
################################################################

A = []
B = []
C = []

for i in range(12):
    valor = int(input("Digite um valor para A: "))

    while valor % 2 != 0 and valor % 3 != 0:
        print("Valor invalido. Deve ser divisivel por 2 ou 3.")
        valor = int(input("Digite outro valor para A: "))

    A.append(valor)

for i in range(12):
    valor = int(input("Digite um valor para B: "))

    while valor % 5 == 0:
        print("Valor invalido. Nao pode ser multiplo de 5.")
        valor = int(input("Digite outro valor para B: "))

    B.append(valor)

C = A + B

print("Vetor C:")

for valor in C:
    print(valor)
