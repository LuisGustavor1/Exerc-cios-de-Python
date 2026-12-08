Dados_pessoal = []
Total_de_pessoas = []
maior = menor = 0

for c in range(1, 5):
    Dados_pessoal.append(str(input('Nome: ')))
    Dados_pessoal.append(int(input('Peso: ')))
    if len(Total_de_pessoas) == 0:
        maior = menor = Dados_pessoal[1]
    else:
        if Dados_pessoal[1] > maior:
            maior = Dados_pessoal[1]
        if Dados_pessoal[1] < menor:
            menor = Dados_pessoal[1]
    Total_de_pessoas.append(Dados_pessoal[:])
    Dados_pessoal.clear()

print('-'*40)
print(f'Lista de pessoas')
print(Total_de_pessoas)
print('-'*40)
print(f'Total de pessoas: {len(Total_de_pessoas)}')
print('-'*40)
print(f'Maior peso {maior}Kg. Peso de ', end='')
for p in Total_de_pessoas:
    if p [1] == maior:
        print(f'[{p[0]}] ', end='')
print()
print('-'*40)
print(f'Menor peso {menor}Kg. Peso de ', end='')
for p in Total_de_pessoas:
    if p [1] == menor:
        print(f'[{p[0]}] ', end='')
print()
