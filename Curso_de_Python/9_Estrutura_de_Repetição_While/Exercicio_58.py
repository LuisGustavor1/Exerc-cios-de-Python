from time import sleep
num1 = int(input('Primeiro valor: '))
num2 = int(input('Segundo valor: '))
sair = False
while not sair:
    option = input('[ 1 ] Somar\n'
                   '[ 2 ] Subtrair\n'
                   '[ 3 ] Multiplicar\n'
                   '[ 4 ] Dividir\n'
                   '[ 5 ] Maior e Menor\n'
                   '[ 6 ] Novos números\n'
                   '[ 7 ] Sair\n'
                   '>>>> Qual é a sua opção? ').strip().upper()
    option = option[:2]
    if option.isalnum():
        if option in ('SO', '1'):
            option = 1
        elif option in ('SU', '2'):
            option = 2
        elif option in ('MU', '3'):
            option = 3
        elif option in ('DI', '4'):
            option = 4
        elif option in ('MA', '5'):
            option = 5
        elif option in ('NO', '6'):
            option = 6
        elif option in ('SA', '7'):
            option = 7
        else:
            print('Opção inválida. Tente novamente')
            continue
        if option == 1:
            print('A soma de {} + {} = {} ' .format(num1, num2, num1 + num2))
        elif option == 2 :
            print('A subtração de {} - {} = {}'.format(num1, num2, num1 - num2))
        elif option == 3:
            print('A multiplicação de {} x {} = {}'.format(num1, num2, num1 * num2))
        elif option == 4:
            print('A divisão de {} / {} = {}'.format(num1, num2, num1 / num2))
        elif option == 5:
            if num1 > num2:
                print('O maior é {} e o menor é {}'.format(num1, num2))
            elif num2 > num1:
                print('O maior é {} e o menor é {}'.format(num2, num1))
            else:
                print('Os dois números são iguais!')
        elif option == 6:
            print('Informe os números novamente: ')
            num1 = int(input('Primeiro valor: '))
            num2 = int(input('Segundo valor: '))
        elif option == 7 :
            sair = True
            print('Saindo do programa...')
    print('=-=' * 10)
    sleep(2)