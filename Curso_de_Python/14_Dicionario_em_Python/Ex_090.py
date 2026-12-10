from random import randint
from time import sleep
from operator import itemgetter
Jogo = {
    'Ana Castelo': randint(1, 6),
    'Ana Braga': randint(1, 6),
    'Ana Clara': randint(1, 6),
    'Ana Fertinanda': randint(1, 6),}
Ranking = dict()
for k, v in Jogo.items():
    print(f'{k}: {v}')
    sleep(1)
ranking = sorted(Jogo.items(), key=itemgetter(1), reverse=True)
print('-'*40)
for i, v in enumerate(ranking):
    print(f'{i+1} lugar: {v[0]} com {v[1]}')
    sleep(1)