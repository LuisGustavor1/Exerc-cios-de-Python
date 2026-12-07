Salario = float(input("Qual é o salário? R$ "))
Aumento = (Salario * 15 / 100)
NovoS = Salario + Aumento
print('Um funcionário que ganhava R${:.2f}, com 15% de aumento, passa a receber R${:.2f}'.format(Salario, NovoS))
print('Aumento no salário R${:.2f}'.format(Aumento))