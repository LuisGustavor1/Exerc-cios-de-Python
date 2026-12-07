n1 = int(input('Digite um número para calcular seu Fatorial: '))
f = 1
while n1 > 0:
    print('{}'.format(n1), end=' ')
    print('x' if n1 > 1 else '=', end=' ')
    f *= n1
    n1 -= 1
print(f)