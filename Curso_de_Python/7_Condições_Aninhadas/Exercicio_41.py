r1 = float(input('Primeiro segmento: '))
r2 = float(input('Segundo segmento: '))
r3 = float(input('Terceiro segmento: '))
if r1 < r2 + r3 and r2 < r1 + r3 and r3 < r1 + r2:
    print('Os segmentos acima podem formar triângulo!', end=' ')
    if r1 == r2 == r3:
        print('E equilátero')
    elif r1 != r2 != r3 != r1:
        print('E escaleno')
    else:
        print('Isósceles')
else:
    print('Os segmentos acima não podem formar um trãngulo!')