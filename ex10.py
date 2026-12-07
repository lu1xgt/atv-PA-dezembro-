################################################################
# Descrição:             Lê 10 inteiros e mostra quantos são   #
#                        ímpares e o percentual em relação ao  #
#                        total.                                #
# Parâmetros de entrada: 10 números inteiros digitados pelo    #
#                        usuário.                              #
# Valores de saída:      Total de ímpares e seu percentual.    #
# Autor:                 Luiz Miguel de Siqueira Ribeiro       #
################################################################


def leitor_inteiro(mensagem):
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print("Valor inválido. Digite um número inteiro.")


TOTAL = 10
A = []

for i in range(TOTAL):
    A.append(leitor_inteiro(f"A[{i + 1}]: "))

impares = 0
for valor in A:
    if valor % 2 != 0:
        impares = impares + 1

percentual = impares / TOTAL * 100

print(f"Total de elementos ímpares: {impares}")
print(f"Percentual de ímpares: {percentual:.1f}%")
