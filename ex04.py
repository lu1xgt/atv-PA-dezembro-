#################################################################
# Descrição:             Calcula a área total de uma residência #
#                        somando a área de cada cômodo          #
#                        informado.                             #
# Parâmetros de entrada: Nome, largura e comprimento (em        #
#                        metros) de cada cômodo e a confirmação #
#                        para continuar.                        #
# Valores de saída:      Área de cada cômodo e área total em    #
#                        m².                                    #
# Autor:                 Luiz Miguel de Siqueira Ribeiro        #
#################################################################


def leitor_de_medida(mensagem):
    while True:
        try:
            valor = float(input(mensagem).replace(",", "."))
            if valor > 0:
                return valor
            print("A medida deve ser maior que zero.")
        except ValueError:
            print("Valor inválido. Digite um número.")


area_total = 0
continuar = True

while continuar:
    nome = input("Nome do cômodo: ")
    largura = leitor_de_medida("Largura (m): ")
    comprimento = leitor_de_medida("Comprimento (m): ")

    area = largura * comprimento
    area_total = area_total + area
    print(f"Área de {nome}: {area:.2f} m²")

    resposta = input("Deseja calcular outro cômodo? (SIM/NÃO): ")
    if resposta.strip().upper() in ("NÃO", "NAO", "N"):
        continuar = False

print(f"Área total da residência: {area_total:.2f} m²")
