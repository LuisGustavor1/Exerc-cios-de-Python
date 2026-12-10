from time import sleep

def maior(* numeros):
    cont = maior = 0
    print('-' * 30)
    print('Analisando...')
    for n in numeros:
        print(f'{n} ', end='', flush=True)
        sleep(0.2)
        if cont == 0:
            maior = n
        else:
            if n > maior:
                maior = n
        cont += 1
    print(f'Foram informado {cont} valores ao todo.')
    print(f'O maior valor informado foi {maior}')


maior(2, 4, 6, 8, 10)
maior(1, 3, 5, 7, 9)
maior(2, 3, 5, 7, 11)
maior()