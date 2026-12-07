################################################################
# Descrição:             Lê um vetor A de 20 inteiros e monta  #
#                        B, com a soma de 1 até cada elemento  #
#                        de A.                                 #
# Parâmetros de entrada: 20 números inteiros digitados pelo    #
#                        usuário.                              #
# Valores de saída:      Os elementos do vetor B.              #
# Autor:                 Luiz Miguel de Siqueira Ribeiro       #
################################################################


def leitor_inteiro(mensagem):
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print("Valor inválido. Digite um número inteiro.")


TOTAL = 20
A = []
B = []

for i in range(TOTAL):
    A.append(leitor_inteiro(f"A[{i + 1}]: "))

for valor in A:
    soma = 0
    for numero in range(1, valor + 1):  # para valor menor que 1 a soma é 0
        soma = soma + numero
    B.append(soma)

print("Elementos da matriz B:")
for i in range(TOTAL):
    print(f"B[{i + 1}] = {B[i]}")
