################################################################
# Descrição: Calcular o total de grãos de trigo nas 64 casas.
# Parâmetros de entrada: 18446744073709551615
# Valores de saída: Total de grãos de trigo do tabuleiro.
# Autor: [Yume Pêgo Torres Nascimento]
################################################################

graos = 1
total = 0

for casa in range(64):
    total = total + graos
    graos = graos * 2

print("Total de graos:", total)
