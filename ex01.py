################################################################
# Descrição:             Apresenta as potências de 3 com       #
#                        expoente de 0 a 15, usando laço.      #
# Parâmetros de entrada: Nenhum.                               #
# Valores de saída:      Valores: 1, 3, 9 ... 14348907.        #
# Autor:                 Luiz Miguel de Siqueira Ribeiro       #
################################################################

BASE = 3
resultado = 1  # qualquer valor diferente de zero elevado a 0 é 1

for expoente in range(0, 16):
    print(f"{BASE} elevado a {expoente} = {resultado}")
    # para o próximo expoente, multiplica o valor atual pela base
    resultado = resultado * BASE
