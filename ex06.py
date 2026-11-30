################################################################
# Descrição: Ler 20 temperaturas e calcular menor, maior e media.
# Parâmetros de entrada: 20 temperaturas em graus Celsius.
# Valores de saída: Menor temperatura: 1.00 °C
#Maior temperatura: 20.00 °C
#Média das temperaturas: 10.50 °C.
# Autor: [Yume Pêgo Torres Nascimento]
################################################################

temperaturas = []
soma = 0

for i in range(20):
    temperatura = float(input("Digite a temperatura: "))
    temperaturas.append(temperatura)
    soma = soma + temperatura

menor = temperaturas[0]
maior = temperaturas[0]

for temperatura in temperaturas:
    if temperatura < menor:
        menor = temperatura

    if temperatura > maior:
        maior = temperatura

media = soma / 20

print("Menor temperatura:", menor)
print("Maior temperatura:", maior)
print("Media:", media)
