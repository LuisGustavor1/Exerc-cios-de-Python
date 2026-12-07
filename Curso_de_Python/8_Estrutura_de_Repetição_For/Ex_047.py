soma_pares = 0
contador_pares = 0

soma_impares = 0
contador_impares = 0

print('Sejam os números múltiplos de 3 pertencentes ao intervalo de 1 a 500. Calcule a soma\n'
      'de todos esses números e determine, separadamente, a quantidade e a soma dos múltiplos\n'
      'de 3 pares e dos múltiplos de 3 ímpares. ')
print('Resposta:')
for c in range(3,501, 3):
        if c % 2 == 0:
            contador_pares += 1
            soma_pares += c
        else:
            contador_impares += 1
            soma_impares += c

soma_total = soma_pares + soma_impares
contador_total = contador_pares + contador_impares
print('A soma de todos os {} números ímpares que são múltiplos de 3 é igual a {}'.format(contador_impares,soma_impares))
print('A soma de todos os {} números pares que são múltiplos de 3 é igual a {}'.format(contador_pares,soma_pares))
print('A soma de todos os {} números que são múltiplos de 3 é igual a {}'.format(contador_total,soma_total))