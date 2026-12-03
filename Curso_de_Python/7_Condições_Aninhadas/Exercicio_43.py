print('{:=^40}'.format('LOJA DO PYTHON'))
price = float(input('Preço das compras: R$'))
print('FORMA DE PAGAMENTO')
print('[ 1 ] à vista dinheiro/cheque')
print('[ 2 ] à vista no cartão')
print('[ 3 ] 2x no cartão')
print('[ 4 ] 3x ou mais no cartão')
option = int(input('Qual é a opção? '))
if option == 1:
    print('Sua compra de R${:.2f} vai custa R${:.2f} à vista no dinheiro.'.format(price, price - (price * 10 / 100)))
elif option == 2:
    print('Sua compra de R${:.2f} vai custa R${:.2f} à vista no cartão. '.format(price, price - (price * 5 / 100)))
elif option == 3:
    print('Sua compra de R${:.2f} vai custa 2x R${:.2f} no cartão. '.format(price, price / 2))
elif option == 4:
    vezes = int(input('Quantas vezes?: '))
    print('Sua compra de R${:.2f} vai custa R${:.2f} até {}x no cartão como juros de 20%. '.format(price, (price * 1.2) / vezes, vezes))
else:
    print('Opção inválida')