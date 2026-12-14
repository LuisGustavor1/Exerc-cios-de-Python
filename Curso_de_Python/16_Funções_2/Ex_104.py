def notas(*num, sit=False):
    """
    -> Função para fazer a notas e situações de um aluno.
    :param num:  uma ou mais notas dos alunos.
    :param sit: valor opcional.
    :return: dicionário com várias notas dos alunos.
    """
    r = dict()
    r['total'] = len(num)
    r['maior'] = max(num)
    r['menor'] = min(num)
    r['media'] = sum(num)/len(num)
    if sit:
        if r['media'] >= 7:
            r['situa'] = 'Boa'
        elif r['media'] >= 5:
            r['situa'] = 'Razo'
        else:
            r['situa'] = 'Ruim'
    return r


resposta = notas( 5.5, 2.5, 4.5, sit=True)
print(resposta)
help(notas)