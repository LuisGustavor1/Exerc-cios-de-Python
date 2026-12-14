def aumentar(preco=0, taxa=0, formato=False):
    """
    Aumenta o preço de acordo com uma taxa percentual.

    :param preco: preço original.
    :param taxa: porcentagem de aumento.
    :param formato: se True, retorna o valor formatado como utilidade.
    :return: preço reajustado.
    """
    retorno = preco + (preco * taxa/100)
    return retorno if formato is False else moeda(retorno)


def diminuir(preco=0, taxa=0, formato=False):
    """
    Diminui o preço de acordo com uma taxa percentual.

    :param preco: preço original.
    :param taxa: porcentagem de redução.
    :param formato: se True, retorna o valor formatado como utilidade.
    :return: preço reajustado.
    """
    retorno = preco - (preco * taxa / 100)
    return retorno if formato is False else moeda(retorno)


def dobro(preco=0, formato=False):
    """
    Calcula o dobro de um preço.

    :param preco: preço original.
    :param formato: se True, retorna o valor formatado como utilidade.
    :return: dobro do preço.
    """
    retorno = preco * 2
    return retorno if formato is False else moeda(retorno)


def metade(preco=0, formato=False):
    """
    Calcula a metade de um preço.

    :param preco: preço original.
    :param formato: se True, retorna o valor formatado como utilidade.
    :return: metade do preço.
    """
    retorno = preco / 2
    return retorno if formato is False else moeda(retorno)


def moeda(preco=0, moeda='R$'):
    """
    Formata um valor numérico como utilidade.

    :param preco: valor a ser formatado.
    :param moeda: símbolo da utilidade (padrão: R$).
    :return: valor formatado com duas casas decimais.
    """
    return f'{moeda}{preco:.2f}'.replace('.', ',')

def resumo(preco=0, taxaa=10, taxab=5):
    """
    Exibe um resumo financeiro do preço informado.

    :param preco: preço original.
    :param taxaa: porcentagem de aumento.
    :param taxab: porcentagem de redução.
    :return: não possui retorno; apenas exibe os resultados.
    """
    print('='*30)
    print('RESUMO DO VALOR'.center(30))
    print('='*30)
    print(f'Preço analisado: \t{moeda(preco)}')
    print(f'Dobro do preço: \t{dobro(preco, True)}')
    print(f'Metade do preço: \t{metade(preco, True)}')
    print(f'Aumento em {taxaa}%: \t{aumentar(preco, taxaa, True)}')
    print(f'Diminuiu em {taxab}%: \t{diminuir(preco, taxab, True)}')
    print('='*30)