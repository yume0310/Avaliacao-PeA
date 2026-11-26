################################################################
# Descrição: Calcular a area total de uma residencia.
# Parâmetros de entrada: Nome, largura e comprimento dos comodos.
# Valores de saída: Area de cada comodo e area total.
# Autor: [Yume Pêgo Torres Nascimento]
################################################################

area_total = 0

continuar = "S"

while continuar == "S":
    nome = input("Nome do comodo: ")
    largura = float(input("Largura em metros: "))
    comprimento = float(input("Comprimento em metros: "))

    area = largura * comprimento

    area_total = area_total + area

    print("Comodo:", nome)
    print("Area:", area, "m2")

    continuar = input("Deseja continuar? (S/N): ").upper()

print("Area total da residencia:", area_total, "m2")