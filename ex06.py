################################################################
# Descrição:             Lê 20 temperaturas em Celsius em um   #
#                        vetor e mostra a menor, a maior e a   #
#                        média.                                #
# Parâmetros de entrada: 20 temperaturas (valores reais)       #
#                        digitadas pelo usuário.               #
# Valores de saída:      Menor, maior e média das temperaturas.#
# Autor:                 Luiz Miguel de Siqueira Ribeiro       #
################################################################


def leitor_real(mensagem):
    while True:
        try:
            return float(input(mensagem).replace(",", "."))
        except ValueError:
            print("Valor inválido. Digite um número.")


TOTAL = 20
A = []

for i in range(TOTAL):
    A.append(leitor_real(f"Temperatura {i + 1} (°C): "))

menor = A[0]
maior = A[0]
soma = 0
for temperatura in A:
    if temperatura < menor:
        menor = temperatura
    if temperatura > maior:
        maior = temperatura
    soma = soma + temperatura

print(f"Menor temperatura: {menor:.1f} °C")
print(f"Maior temperatura: {maior:.1f} °C")
print(f"Média das temperaturas: {soma / TOTAL:.1f} °C")
