################################################################
# Descrição:             Lê valores até o usuário digitar um   #
#                        número negativo e mostra soma, média e#
#                        total lidos.                          #
# Parâmetros de entrada: Valores numéricos digitados pelo      #
#                        usuário (o negativo encerra a         #
#                        leitura).                             #
# Valores de saída:      Somatório, média e quantidade de      #
#                        valores lidos.                        #
# Autor:                 Luiz Miguel de Siqueira Ribeiro       #
################################################################


def leitor_de_numero(mensagem):
    while True:
        try:
            return float(input(mensagem).replace(",", "."))
        except ValueError:
            print("Valor inválido. Digite um número.")


soma = 0
quantidade = 0

valor = leitor_de_numero("Digite um valor (negativo para encerrar): ")
while valor >= 0:
    soma = soma + valor
    quantidade = quantidade + 1
    valor = leitor_de_numero("Digite um valor (negativo para encerrar): ")

print(f"Somatório: {soma}")
print(f"Total de valores lidos: {quantidade}")
if quantidade > 0:
    print(f"Média: {soma / quantidade}")
else:
    print("Média: não calculada (nenhum valor lido).")
