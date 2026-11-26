################################################################
# Descrição: Contar os numeros impares e calcular seu percentual.
# Parâmetros de entrada: 10 valores inteiros.
# Valores de saída: Total de impares e percentual de impares.
# Autor: [Yume Pêgo Torres Nascimento]
################################################################

A = []
impares = 0

for i in range(10):
    valor = int(input("Digite um valor inteiro: "))
    A.append(valor)

for valor in A:
    if valor % 2 != 0:
        impares = impares + 1

percentual = (impares / 10) * 100

print("Total de impares:", impares)
print("Percentual de impares:", percentual, "%")