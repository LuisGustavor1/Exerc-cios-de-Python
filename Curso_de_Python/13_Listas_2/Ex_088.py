ficha = list()
while True:
    nome = str(input('Digite o nome: '))
    nota1 = float(input('Digite a primeira nota: '))
    nota2 = float(input('Digite a segunda nota: '))
    media = (nota1 + nota2) / 2
    ficha.append([nome, [nota1, nota2], media])
    continuar = str(input('Quer continuar? [S/N] ')).strip().upper()[0]
    if continuar == 'N':
        break

print('-'*40)
print(f'{"No.":<4}{"NOME":<10}{"MÉDIA":>8}')
print('-'*40)
for i, l in enumerate(ficha):
    print(f'{i:<4}{l[0]:<10}{l[2]:>8.1f}')

while True:
    print('-'*40)
    notas = int(input('Mostra a notas de qual aluno? (999 interrompe): '))
    if notas == 999:
        break
    if notas <= len(ficha) - 1:
        print(f'Notas de {ficha[notas][0]} e {ficha[notas][1]}')
