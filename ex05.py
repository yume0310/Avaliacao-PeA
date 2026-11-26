################################################################
# Descrição: Calcular o quociente inteiro por subtracoes.
# Parâmetros de entrada: Dividendo e divisor.
# Valores de saída: Quociente inteiro da divisao.
# Autor: [Yume Pêgo Torres Nascimento]
################################################################

dividendo = int(input("Digite o dividendo: "))
divisor = int(input("Digite o divisor: "))

if divisor == 0:
    print("Nao e possivel dividir por zero.")

else:
    dividendo_abs = abs(dividendo)
    divisor_abs = abs(divisor)

    quociente = 0

    while dividendo_abs >= divisor_abs:
        dividendo_abs = dividendo_abs - divisor_abs
        quociente = quociente + 1

    if (dividendo < 0 and divisor > 0) or (dividendo > 0 and divisor < 0):
        quociente = -quociente

    print("Quociente inteiro:", quociente)