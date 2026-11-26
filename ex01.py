################################################################
# Descrição: Apresentar as potências de 3, do expoente 0 ao 15.
# Parâmetros de entrada: Nenhum.
# Valores de saída: Potências de 3 do expoente 0 ao 15.
# Autor: [Yume Pêgo Torres Nascimento]
################################################################

potencia = 1

for expoente in range(16):
    print("3 elevado a", expoente, "=", potencia)
    potencia = potencia * 3