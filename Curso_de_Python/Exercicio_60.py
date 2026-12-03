print('='*15)
print('Gerador de PA')
print('='*15)
termo = int(input('Primeiro termo: '))
razao = int(input('Razõa da PA: '))
cont = 1
while cont <= 10:
    print('{} -> '.format(termo), end='')
    termo += razao
    cont += 1
print('FIM')