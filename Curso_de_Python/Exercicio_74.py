tupla = ()
tupla1 = (1,2,2,4,5,6,7,8,)
while True:
    numero = int(input('Digite um número: '))
    tupla += (numero,)
    if len(tupla) == 4:
        break
tupla2 = tupla + tupla1
if 9 in tupla2:
    print(f'O número 9 aparace {tupla2.count(9)} vezes')
else:
    print('O número 9 não tem nenhum na lista')
if 3 in tupla2:
    print(f'O número 3 aparece na posição {tupla2.index(3)+1}°')
else:
    print('O numero 3 não tem nenhum na lista')

print(f'Os valores digitados foram: {tupla}')
print(f'Os valores pares foram ', end='' )
for i in tupla:
    if i % 2 == 0:
        print(i, end=' ')