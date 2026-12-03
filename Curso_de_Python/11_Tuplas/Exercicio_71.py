numero = ('zero', 'um', 'dois', 'tres', 'quatro', 'cinco')
for c in numero:
    Digito = int(input('Digite um numero entre 0 e 5: '))
    if Digito <= 5:
        print(numero[Digito])
        break
    else:
        print('Tente novamente')
        continue


