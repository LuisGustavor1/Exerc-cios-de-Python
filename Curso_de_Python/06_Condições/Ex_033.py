salario =  float(input('Digite o salário do funcionário: '))
if salario <= 1250:
    novo = salario + (salario * 15 / 100)
else:
    novo = salario + (salario * 10 / 100)
print('O novo salário so funcionário é R${:.2f}'.format(novo))
