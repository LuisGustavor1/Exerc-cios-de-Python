def data():
    from datetime import date
    atual = date.today().year
    idade = atual - ano

    if idade < 16:
        print(f'Você tem {idade} e ainda não pode vota.')
    elif idade >= 16 and idade < 18:
        print(f'Você tem {idade} e o voto e opcional.')
    elif idade >= 18 and idade < 65:
        print(f'Você tem {idade} e o voto e obrigatório.')
    else:
        print(f'Você tem {idade} e o voto e opcional.')


ano = int(input('Digite o ano de nascimento: '))
data()