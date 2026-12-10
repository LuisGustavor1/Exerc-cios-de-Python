def area(larg, comp):
    a = larg * comp
    print('-'*30)
    print(f'A área de um terreno {larg}x{comp} é de {a}m².')


print('     Controle de Terrenos')
print('-'*30)
largura = float(input('Largura: (m)'))
comprimento = float(input('Comprimento: (m)'))
area(largura, comprimento)
