print('='*15)
print('Gerador de PA')
print('='*15)
termo = int(input('Primeiro termo: '))
razao = int(input('Razõa da PA: '))
cont = 1
total = 0
mais = 10
while mais != 0:
    total += mais
    while cont <= total:
        print('{} -> '.format(termo), end='')
        termo += razao
        cont += 1
    print('!PAUSA')
    mais =  int(input('Quantos termos mais? :'))
print('Total de PA {}'.format(total))