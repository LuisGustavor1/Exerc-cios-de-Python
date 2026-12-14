def validar_numeros(msg):
    """
    Solicita um número ao usuário e valida a entrada.

    Aceita números inteiros e decimais, utilizando
    ponto ou vírgula como separador decimal.

    :param msg: mensagem exibida ao solicitar o número.
    :return: número convertido para float.
    """
    while True:
        entrada = input(msg).strip().replace(',', '.')

        if not entrada or entrada.count('.') > 1. or not entrada.replace('.', '').isdigit():
            print(f'\033[0;31mERRO! "{entrada}" é um número inválido!\033[m')
        else:
            return float(entrada)
