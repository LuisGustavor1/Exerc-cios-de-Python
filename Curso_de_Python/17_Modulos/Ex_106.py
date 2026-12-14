from utilidade import moeda

preco = float(input('Digite o preço: R$ '))
print(f'O dobro de {moeda.moeda(preco)} é {moeda.dobro(preco, True)}')
print(f'A metade de {moeda.moeda(preco)} é {moeda.metade(preco, True)}')
print(f'Aumentando em 10% de {moeda.moeda(preco)} fica {moeda.aumentar(preco, 10, True)}')
print(f'Diminuindo em 5% de {moeda.moeda(preco)} fica {moeda.diminuir(preco, 5, True)}')