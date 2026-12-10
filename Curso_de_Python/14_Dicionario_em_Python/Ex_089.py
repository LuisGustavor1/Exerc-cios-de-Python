Aluno = dict()
Aluno['Nome'] = str(input('Nome: '))
Aluno['Media'] = float(input('Media: '))
if Aluno['Media'] >= 7:
    Aluno ['situação'] = 'Aprovado'
elif Aluno['Media'] >= 5:
    Aluno ['situação'] = 'Recuperação'
else:
    Aluno ['situação'] = 'Reprovado'
print('-'*40)
for k, v in Aluno.items():
    print(f'  -{k} é igual a {v}')
print('-'*40)
