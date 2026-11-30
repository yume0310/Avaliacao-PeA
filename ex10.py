################################################################
# Descrição: Contar os numeros impares e calcular seu percentual.
# Parâmetros de entrada: 1,2,3,4,5,6,7,8,9,10.
# Valores de saída: Quantidade de números ímpares: 5
#Percentual de números ímpares: 50.00%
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
