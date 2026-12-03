soma = cont = media = maior = menor = 0
s = 'Ss'
while s in 'Ss':
    n = int(input('Digite um número:'))
    soma +=n
    cont += 1
    if cont == 1:
        maior = menor = n
    else:
        if n > maior:
            maior = n
        if n < menor:
            menor = n
    s = str(input('Quer continuar? [S/N]')).strip().upper()
media = soma/cont
print('Você digitou {} números e a média foi {:.1f}'.format(cont, media))
print('O maior valor foi {} e o menor foi {}'.format(maior, menor))

