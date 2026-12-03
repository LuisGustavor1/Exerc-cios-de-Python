print('='*30)
print(f'{'CAIXA ELETRÔNICO':^30}')
print('='*30)
valor = int(input('Que valor você quer sacar? R$ '))
cedula = 50
total_de_cedula = 0
while True:
    if valor >= cedula:
        valor -= cedula
        total_de_cedula += 1
    else:
        if total_de_cedula > 0:
            print(f'Total de {total_de_cedula} cédulas de R${cedula}')
        elif cedula == 50:
            cedula = 20
        elif cedula == 20:
            cedula = 10
        elif cedula == 10:
            cedula = 1
        total_de_cedula = 0
    if valor == 0:
        if total_de_cedula > 0:
            print(f'Total de {total_de_cedula} cédulas de R${cedula}')

        break
print('='*30)
print('Volte sempre!')
