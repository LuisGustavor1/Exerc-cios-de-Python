from random import randint
soma = cont = 0
while True:
    n = int(input('Digite um valor: '))
    computador = randint(0, 10)
    pi = input('Par ou Ímpar? [P/I] ').strip().upper()[0]
    soma = (n + computador) % 2
    total = n + computador
    if (n + computador) % 2 == 0:
        if pi == 'P':
            print(f'Você jogou {n} e o computador jogou {computador} total {total:.0f} DUE PAR!\nVocê ganhou!')
            cont += 1
        else:
            print(f'Você jogou {n} e o computador jogou {computador} total {total:.0f} DUE PAR!\nO computador ganhou!')
            break
    if (n + computador) % 2 != 0:
        if pi == 'I':
            print(f'Você jogou {n} e o computador jogou {computador} total {total:.0f} DUE ÍMPAR!\nVocê ganhou!')
            cont += 1
        else:
            print(f'Você jogou {n} e o computador jogou {computador} total {total:.0f} DUE ÍMPAR!\nO computador ganhou!')
            break
print(f'Game Over! Total de {cont} vitorias!')
