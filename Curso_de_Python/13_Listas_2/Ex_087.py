from random import randint
from time import sleep
lista = list()
jogos = list()
print('-'*55)
print('{:^55}'.format('Jogo da Sorte'))
print('-'*55)
valor = int(input('Quantos jogos deseja sortear? '))
total = 1
while total <= valor:
    cont = 0
    while True:
        numero = randint(1, 60)
        if numero not in lista:
           lista.append(numero)
           cont += 1
        if cont >= 6:
            break
    lista.sort()
    jogos.append(lista[:])
    lista.clear()
    total += 1
print('-'*55)
print('{:^55}'.format(f'SOTERANDO {valor} JOGOS'))
print('-'*55)

for i, l in enumerate(jogos):
    print(f'Jogo {i+1}: {l}')
    sleep(1)
