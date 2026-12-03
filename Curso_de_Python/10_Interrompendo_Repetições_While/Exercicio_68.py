print('=-'*15)
print('     CADASTRE UMA PESSOA')
print('=-'*15)
total_de_pessoas = media = maior_de_idade = menor_de_idade = muleres = homem =0
while True:
    idade=int(input('Digite sua idade: '))
    sexo = ' '
    while sexo not in 'MF':
        sexo=input('Digite seu sexo: [M/F] ').upper().strip()[0]
    sair = input('Deseja continuar? [S/N] ').upper().strip()[0]
    total_de_pessoas += 1
    if idade:
        if idade >= 18:
            maior_de_idade += 1
        else:
            menor_de_idade += 1
    if sexo == 'M':
        homem += 1
    if sexo == 'F' :
        muleres += 1
    if sair == 'N':
            break
print('=-'*15)
print(f'Total de pessoas com mais de 18 anos: {maior_de_idade}')
print(f'Total de pessoas com menos de 18 anos: {menor_de_idade}')
print(f'Total de mulheres: {muleres}')
print(f'Total de homem: {homem}')
print(f'Total de pessoas: {total_de_pessoas}')
