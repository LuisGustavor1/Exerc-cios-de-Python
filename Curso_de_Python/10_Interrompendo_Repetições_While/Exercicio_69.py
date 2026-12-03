m1000 = total = 0
maior = menor = 0
nome_maior = nome_menor = produto = ''
while True:
    produto = input('Nome de Produto: ')
    price = float(input('Preço: R$'))
    total +=price
    if total == price:
        menor = maior = price
        nome_menor = nome_maior = produto
    else:
        if price > maior:
            maior = price
            nome_maior = produto
        if price < menor:
            menor = price
            nome_menor = produto

    if price >= 1000:
        m1000 +=1
    sair = ' '
    while sair not in 'SN':
        sair = input('Quer continuar? [S/N]').strip().upper()[0]
    if sair in 'Nn':
        break
print(f'O total da compra foi R${total:.2f}')
if m1000 > 0:
    print(f'Temos {m1000} produtos custando mais de R$1000.00')
print(f'O produto mais barato foi o {nome_menor} que custa R${menor:.2f}')
print(f'O produto mais caro foi o {nome_maior} que custa R${maior:.2f}')