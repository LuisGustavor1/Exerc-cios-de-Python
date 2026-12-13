def fatorial(n, show=False):
    """
    -> Calcula o Fatorial de um número.
    :param n: O número a ser calculado.
    :param show: (opcional) Mostra o valor a ser calculado.
    :return: O valor do Fatorial de um número n.
    """

    f = 1
    for i in range(n, 0, -1):
        if show:
            print(i, end=' ')
            if i > 1:
                print(' x ', end=' ')
            else:
                print(' = ', end=' ')
        f *= i
    return f


print(fatorial(5, True))
print(fatorial(5, False))