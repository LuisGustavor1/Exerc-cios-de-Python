lista = list()
lista_par = list()
lista_impar = list()

while True:
    lista.append (int(input('Digite um valor: ')))
    continuar = str(input('Quer continuar? [S/N] ')).strip().upper()[0]
    if continuar == 'N':
        break
        
for i, v in enumerate(lista):
    if v % 2 == 0:
        lista_par.append(v)
    else:
        lista_impar.append(v)

print(lista)
print(lista_par)
print(lista_impar)
