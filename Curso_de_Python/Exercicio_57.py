from random import randint
Computador = randint(1, 10)
acertou = False
tentativas = 0

print('Sou seu computador...\n'
      'Acabei de pessar em um número entre 1 e 10.\n'
      'Será que você consegue adivinhar?')

while not acertou:
    jogador = int(input('Qual é sue palpite? '))
    tentativas += 1
    if jogador == Computador:
        acertou = True
    else:
        if jogador < Computador:
            print('Mais... Tente novamente!')
        else:
            print('Menos... Tente novamente!')
    if tentativas <= 2:
        s = 'Deve muita sorte!'
    elif tentativas < 5:
        s = 'Boa!'
    elif tentativas >= 5:
        s = 'Não teve muita sorte!'
print('Acertou com {} tentativas. {}'.format(tentativas, s))