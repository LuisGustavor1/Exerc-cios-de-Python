lista = []

while True:
    valor = int(input('Digite um valor: '))
    lista.append(valor)
    continuar = input('Quer continuar? [S/N] ').strip().upper()[0]
    if continuar in 'N':
        break

print(len(lista))
lista.sort(reverse=True)
print(lista)
if 5 in lista:
    print('O valor 5 apareceu na lista.')
else:
    print('O valor 5 não apareceu na lista.')