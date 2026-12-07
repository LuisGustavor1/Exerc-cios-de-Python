mais_velho = 0
mais_novo = 0
nome_mais_velho = ''
nome_mais_novo = ''

homens = 0
mulheres = 0

primeira_mulher = True
mais_velha_mulher = 0
mais_nova_mulher = 0
nome_mais_velha_mulher = ''
nome_mais_nova_mulher = ''
for c in range(1,5):
    print('{:=^19}' .format(' {}° PESSOA '.format(c)))
    nome = str(input('Nome: ')).strip()
    idade = int(input('Idade: '))
    sexo = str(input('Sexo [M/F]: ')).strip().upper()
    if c == 1:
        mais_velho = idade
        mais_novo = idade
        nome_do_mais_velho = nome
        nome_do_mais_novo = nome

    else:
        if idade > mais_velho:
            mais_velho = idade
            nome_do_mais_velho = nome

        if idade < mais_novo:
            mais_novo = idade
            nome_do_mais_novo = nome

    if sexo == 'M':
        homens += 1
    else:
        mulheres += 1

        if primeira_mulher:
            mais_velho_mulher = idade
            mais_novo_mulher = idade
            nome_do_mais_velho_mulher = nome
            nome_do_mais_novo_mulher = nome
            primeira_mulher = False

        else:
            if idade > mais_velho_mulher:
                mais_velho_mulher = idade
                nome_do_mais_velho_mulher = nome

            if idade < mais_novo_mulher:
                mais_novo_mulher = idade
                nome_do_mais_novo_mulher = nome
print('A pessoa mais velho tem {} anos e se chama {}.'.format(mais_velho, nome_do_mais_velho))
print('A pessoa mais novo tem {} anos e se chama {}.'.format(mais_novo, nome_do_mais_novo))
print('Ao todo são {} mulheres e {} homens.'.format(mulheres,homens))
if mulheres > 0:
    print('A mulher mais velhar é {} e tem {} anos.'.format(nome_do_mais_velho_mulher, mais_velho_mulher))
    print('A mulher mais nova é {} e tem {} anos'.format(nome_do_mais_novo_mulher, mais_novo_mulher))
else:
    print('Nenhuma mulher foi cadastrada.')