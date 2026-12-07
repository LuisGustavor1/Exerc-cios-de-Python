from datetime import date
atual = date.today().year
nacimento = int(input('Ano de nacimento: '))
idade = atual - nacimento
print('Quem nasceu em {} tem {} anos em {}'.format(nacimento, idade, atual))
if idade == 18:
    print('Você tem que se alistar este ano!')
elif idade > 18:
    print('Você já deveria ter se alistado há {} anos!'.format(idade - 18))
    print('Seu alistamento foi em {}'.format(nacimento + 18))
else:
    print('Você tem que se alistar daqui há {} anos!'.format(18 - idade))
    print('Seu alistamento vai ser em {}'.format(nacimento + 18))
