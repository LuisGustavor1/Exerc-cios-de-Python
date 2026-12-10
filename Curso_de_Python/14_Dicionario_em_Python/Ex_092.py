jogador = dict()
gols = list()
jogador['Nome'] = str(input('Nome do Jogador: '))
partidas = int(input(f'Quantas partidas {jogador['Nome']} jogou: '))
for c in range(0, partidas):
    gols.append (int(input(f'   Quantos gols na partida {c+1}°?: ')))
jogador['Gols'] = gols.copy()
jogador['Total'] = sum(gols)
jogador['Partidas'] = partidas
print('-'*40)
print(jogador)
print('-'*40)
for k, v in jogador.items():
    print(f'{k} tem o valor {v}')
print('-'*40)
print(f'O jogador {jogador["Nome"]} jogou {partidas} partidas.')
for c, v in enumerate(jogador['Gols']):
    print(f'    => Na partida {c+1}, fez {v} gols.')
print(f'Foi um total de {jogador["Total"]} gols.')