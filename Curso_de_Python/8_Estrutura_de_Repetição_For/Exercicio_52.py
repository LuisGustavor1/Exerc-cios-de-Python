frase = str(input('Digite uma frase: ')).strip().upper()
palavras = frase.split()
junto = ''.join(palavras)
inverso = junto[::-1]
print('Você digitou a frase {} ao contrário ficarar assim {}'.format(junto, inverso))
if inverso == junto:
    print('Temos um palíndromo')
else:
    print('Não e um palíndromo')
