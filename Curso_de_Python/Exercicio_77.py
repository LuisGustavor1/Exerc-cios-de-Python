lista_numeros = []
maior = 0
menor = 0

for c in range(0, 5):
    lista_numeros.append(int(input(f'Digite o valor para a Posição {c +1}: ')))
    if c == 0:
        maior = menor = lista_numeros[c]
    else:
        if lista_numeros[c] > maior:
            maior = lista_numeros[c]
        if lista_numeros[c] < menor:
            menor = lista_numeros[c]
print('=-' * 30)
print(f'Você digitou os valores {lista_numeros}')

print(f'O maior valor digitado foi {maior} na posições ', end='')
for i, v in enumerate(lista_numeros):
    if v == maior:
        print(f'{i+1}...', end='')
print()

print(f'O menor valor digitado foi {menor} na posições ', end='')
for i, v in enumerate(lista_numeros):
    if v == menor:
        print(f'{i+1}...', end='')
print()