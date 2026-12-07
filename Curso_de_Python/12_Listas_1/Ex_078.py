lista = list()
while True:
    Valor=int(input('Digite um valor: '))

    if Valor not in lista:
        lista.append(Valor)
    else:
        print("Valor repetido ")

    continuar = input('Deseja continuar? [S/N] ').strip().upper()[0]
    if continuar=='N':
        break

print(lista)