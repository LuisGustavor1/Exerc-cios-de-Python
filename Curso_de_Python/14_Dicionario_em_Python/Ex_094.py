time = list()
jogador = dict()
gols = list()
while True:
    jogador.clear()
    jogador['Nome'] = str(input('Nome do Jogador: '))
    partidas = int(input(f'Quantas partidas {jogador['Nome']} jogou: '))
    gols.clear()
    for c in range(0, partidas):
        gols.append (int(input(f'   Quantos gols na partida {c+1}°?: ')))
    jogador['Gols'] = gols.copy()
    jogador['Total'] = sum(gols)
    time.append(jogador.copy())
    while True:
        resp = str(input('Quer continuar? [S/N] ')).strip().upper()[0]
        if resp in 'SN':
            break
        print('ERRO! Responda apenas S ou N.')
    if resp == 'N':
        break
print('-'*40)
print('Cod', end=' ')
for i in jogador.keys():
    print(f'{i:<15} ', end=' ')
print()
print('-'*40)
for k, v in enumerate(time):
    print(f'{k :>3}', end=' ')
    for d in v.values():
        print(f'{str(d):<15} ', end='')
    print()
print('-'*40)
while True:
    busca = int(input('Mostrar dados de qual jogador? (999 para parar): '))
    if busca == 999:
        break
    if busca >= len(time):
        print(f'ERRO! Não existe um jogador com {busca}!')
    else:
        print(f' -- LEVANTEMENTO DO JOGADOR {time[busca]["Nome"]}:')
        for i, g in enumerate(time[busca]["Gols"]):
            print(f'    No jogo {i+1} fez {g} gols.')
    print('-'*40)
print('<<VOLTE SEMPRE>>')