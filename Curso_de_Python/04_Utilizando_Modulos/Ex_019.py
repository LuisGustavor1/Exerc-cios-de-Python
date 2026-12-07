from random import shuffle
aluno1 = str(input('Digite o primeiro aluno: '))
anluo2 = str(input('Digite o segundo aluno: '))
aluno3 = str(input('Digite o terceiro aluno: '))
anluo4 = str(input('Digite o quarto aluno: '))
lista = [aluno1, anluo2, aluno3, anluo4]
# ordenado = sorted(lista)
shuffle(lista)
print('A ordem de apresentação será')
print(lista)