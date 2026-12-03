lista_escolar = (
    ('Caderno', 18.90),
    ('Lápis', 2.50),
    ('Caneta', 3.00),
    ('Borracha', 1.50),
    ('Apontador', 2.00),
    ('Régua', 4.50),
    ('Mochila', 89.90),
    ('Estojo', 15.00),
    ('Cola', 5.00),
)
print('=' * 30)
print(f'{"LISTA ESCOLAR":^30}')
print('=' * 30)

total = 0

for itens , preso in lista_escolar:
    print(f'{itens:.<20} R$ {preso:>6.2f}')
    total += preso

print('=' * 30)
print(f'{"TOTAL":.<20} R${total:>6.2f}')