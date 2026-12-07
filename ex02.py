################################################################
# Descrição:             Soma os grãos de trigo dos 64 quadros #
#                        do tabuleiro de xadrez (dobrando a    #
#                        cada quadro).                         #
# Parâmetros de entrada: Nenhum.                               #
# Valores de saída:      Total de grãos de trigo no tabuleiro. #
# Autor:                 Luiz Miguel de Siqueira Ribeiro       #
################################################################

graos_iniciais = 1  # primeiro quadro: um grão
total = 0

for quadro in range(1, 65):
    total = total + graos_iniciais
    graos_iniciais = graos_iniciais * 2  # próximo quadro: o dobro

print(f"Total de grãos nos 64 quadros: {total}")
