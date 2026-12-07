################################################################
# Descrição:             Lê A (divisíveis por 2 ou 3) e B (não #
#                        múltiplos de 5), 12 valores cada, e   #
#                        junta em C.                           #
# Parâmetros de entrada: 12 inteiros para A e 12 inteiros para #
#                        B (o programa valida a entrada).      #
# Valores de saída:      Os 24 elementos da matriz C.          #
# Autor:                 Luiz Miguel de Siqueira Ribeiro       #
################################################################


def leitor_inteiro(mensagem):
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print("Valor inválido. Digite um número inteiro.")


TOTAL = 12
A = []
B = []

for i in range(TOTAL):
    valor = leitor_inteiro(f"A[{i + 1}] (divisível por 2 ou 3): ")
    while valor % 2 != 0 and valor % 3 != 0:
        print("Valor recusado: não é divisível por 2 nem por 3.")
        valor = leitor_inteiro(f"A[{i + 1}] (divisível por 2 ou 3): ")
    A.append(valor)

for i in range(TOTAL):
    valor = leitor_inteiro(f"B[{i + 1}] (não múltiplo de 5): ")
    while valor % 5 == 0:
        print("Valor recusado: é múltiplo de 5.")
        valor = leitor_inteiro(f"B[{i + 1}] (não múltiplo de 5): ")
    B.append(valor)

C = []
for valor in A:
    C.append(valor)
for valor in B:
    C.append(valor)

print("Elementos da matriz C:")
for i in range(len(C)):
    print(f"C[{i + 1}] = {C[i]}")
