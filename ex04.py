################################################################
# Descrição: Calcular a area total de uma residencia.
# Parâmetros de entrada: Nome do cômodo: sala;Largura do cômodo em metros: 4;Comprimento do cômodo em metros: 5;Área do(a) sala: 20.00 m²;Deseja calcular outro cômodo? (SIM/NÃO): SIM.
#Nome do cômodo: cozinha;Largura do cômodo em metros: 3;Comprimento do cômodo em metros: 4;Área do(a) cozinha: 12.00 m²;Deseja calcular outro cômodo? (SIM/NÃO): SIM
#Nome do cômodo: banheiro;Largura do cômodo em metros: 2;Comprimento do cômodo em metros: 3;Área do(a) banheiro: 6.00 m²;Deseja calcular outro cômodo? (SIM/NÃO): NÃO
# Valores de saída: Área total da residência: 38.00 m²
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
