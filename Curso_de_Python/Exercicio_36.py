n1 = int(input('Digite um número: '))
print('Escolha uma das bases para conversão:')
print('[ 1 ] converter para Binário')
print('[ 2 ] converter para Octal')
print('[ 3 ] converter para Hexadecimal')
option = int(input('Sua opção: '))
if option == 1:
    print('{} convertido para binário é igual a {}'.format(n1, bin(n1)[2:]))
elif option == 2:
    print('{} convertido para octal é igual a {}'.format(n1, oct(n1)[2:]))
elif option == 3:
    print('{} convertido para hexadecimal é igual a {}'.format(n1, hex(n1)[2:]))
else:
    print('Opção invalida!')