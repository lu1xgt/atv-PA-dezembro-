################################################################
# Descrição:             Lê 15 reais em A e monta B: índice par#
#                        é dividido por 2, índice ímpar        #
#                        multiplicado por 1.5.                 #
# Parâmetros de entrada: 15 números reais digitados pelo       #
#                        usuário.                              #
# Valores de saída:      Os elementos do vetor B.              #
# Autor:                 Luiz Miguel de Siqueira Ribeiro       #
################################################################

# Observação: os índices são contados a partir de 1 (A[1] é o primeiro
# elemento), como diz no enunciado da lista de exercícios.


def leitor_real(mensagem):
    while True:
        try:
            return float(input(mensagem).replace(",", "."))
        except ValueError:
            print("Valor inválido. Digite um número.")


TOTAL = 15
A = []
B = []

for i in range(TOTAL):
    A.append(leitor_real(f"A[{i + 1}]: "))

for i in range(TOTAL):
    indice = i + 1  # índice contado a partir de 1
    if indice % 2 == 0:
        B.append(A[i] / 2)
    else:
        B.append(A[i] * 1.5)

print("Elementos da matriz B:")
for i in range(TOTAL):
    print(f"B[{i + 1}] = {B[i]}")
