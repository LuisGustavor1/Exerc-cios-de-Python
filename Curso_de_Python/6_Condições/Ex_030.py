km = int(input('Qual é a distância da sua viagem?: '))
print('Você está prestes a começar uma viagem de {:.2f}km'.format(km))
preco = km * 0.50 if km <= 200 else km * 0.45
print('E o preço da sua passagem será de R$ {:.2f}'.format(preco))
