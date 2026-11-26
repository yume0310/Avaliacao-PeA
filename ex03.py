################################################################
# Descrição: Somar, calcular a media e contar valores positivos.
# Parâmetros de entrada: Valores numericos, encerrando com negativo.
# Valores de saída: Somatorio, media e quantidade de valores.
# Autor: [Yume Pêgo Torres Nascimento]
################################################################

soma = 0
quantidade = 0

valor = float(input("Digite um valor: "))

while valor >= 0:
    soma = soma + valor
    quantidade = quantidade + 1

    valor = float(input("Digite outro valor: "))

if quantidade > 0:
    media = soma / quantidade

    print("Somatorio:", soma)
    print("Media:", media)
    print("Quantidade:", quantidade)
else:
    print("Nenhum valor foi contabilizado.")