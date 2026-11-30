################################################################
# Descrição: Apresentar as potências de 3, do expoente 0 ao 15.
# Parâmetros de entrada: 3,9,27,81,243,729,2187.6561,19683,59049,177147,531441,1594323,4782969, 14348907
# Valores de saída: Potências de 3 do expoente 0 ao 15.
# Autor: [Yume Pêgo Torres Nascimento]
################################################################

potencia = 1

for expoente in range(16):
    print("3 elevado a", expoente, "=", potencia)
    potencia = potencia * 3
