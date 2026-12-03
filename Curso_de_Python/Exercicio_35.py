casa = float(input('Valor da casa: R$'))
Salario = float(input('Salario do comprador: R$'))
anos = int(input('Quantos anos de financiamento: '))
parcelas = casa / ( 12 * anos)
valor2 = (Salario * 30 / 100)
print('Para pagar uma casa de R${:.2f} em {} anos a parcelas será de R${:.2f} '.format(casa, anos, parcelas))
if parcelas <= valor2:
    print('Imprésmito APROVADO!')
else:
    print('Impréstimo NEGADO!')
