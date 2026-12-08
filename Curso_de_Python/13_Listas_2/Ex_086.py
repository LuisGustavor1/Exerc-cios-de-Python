matriz = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
spar = mai = scol = 0
for l in range(0, 3):
    for c in range(0, 3):
        matriz[l][c] = int(input(f'Digite um valor para [{l}, {c}]: '))
print('-'*40)
for l in range(0, 3):
    scol += matriz[l][2]
    for c in range(0, 3):
        print(f'[{matriz[l][c]:^5}]', end='')
        if matriz[l][c] % 2 == 0:
            spar += matriz[l][c]
        if c == 0 or matriz[1][c] > mai:
            mai = matriz[1][c]
    print()
print('-'*40)
print(f'A soma dos valores pares são {spar}')
print('-'*40)
print(f'A soma dos valores da terceira coluna {scol}')
print('-'*40)
print(f'O valor da segunda linha é {mai}')