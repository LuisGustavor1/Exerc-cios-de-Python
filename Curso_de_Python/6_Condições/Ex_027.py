from random import randint
from time import sleep
computador = randint(0,10)
print('-=-'*20)
print('Vou pensar em um número entre 0 e 10. Tente adivinhar...')
print('-=-'*20)
jogador = int(input('Em que número eu pensei? '))
print('PROCESSANDO...')
sleep(2)
if jogador == computador:
    print('Voce acertou!')
else:
    print('Você perdeu! Eu pensei {} e não no {}'.format(computador, jogador))
