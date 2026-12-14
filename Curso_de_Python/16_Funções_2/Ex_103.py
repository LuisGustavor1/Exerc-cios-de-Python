def validar_numeros():
    while True:
        n = str(input('Digite um número: ')).strip()
        if n.isnumeric():
            numero = int(n)
            print(f'Você digitou o número {numero}')
            break
        else:
            print('\033[0;31mERRO! Digite um número inteiro válido.\033[m')


validar_numeros()