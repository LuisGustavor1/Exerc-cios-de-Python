import random

numeros =(1,2,3,4,5,6,7,8,9)

sorteado1 = random.choice(numeros)
sorteado2 = random.choice(numeros)

if sorteado1 > sorteado2:
    print(f'Maior numero sorteado {sorteado1}')
    print('Menor numero sorteado {}'.format(sorteado2))
else:
    print(f'Maior numero sorteado {sorteado2}')
    print('Menor numero sorteado {}'.format(sorteado1))