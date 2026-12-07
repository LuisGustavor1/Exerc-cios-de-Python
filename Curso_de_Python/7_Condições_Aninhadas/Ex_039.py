nota1 = float(input('Digite a primeira nota: '))
nota2 = float(input('Digite a segunda nota: '))
media = (nota1 + nota2) / 2
if media >= 7:
    print('Sua media foi {:.1f} APROVADO!'.format(media))
elif 7 > media >= 5:
    print('Sua media foi {:.1f} você esta de RECUPERAÇÃO!'.format(media))
elif media < 5:
    print('REPROVADO!')
