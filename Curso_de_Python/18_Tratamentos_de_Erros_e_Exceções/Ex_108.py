def inteiro(valor):
    while True:
        try:
            num = int(input(valor))
        except (ValueError, TypeError):
            print('\033[31mERRO: por favor digite um número inteiro.\033[m')
            continue
        except (KeyboardInterrupt):
            print('\n\033[31mEntrada de dados interrompida.\033[m')
            return 0
        else:
            return num


def real(valor):
    while True:
        try:
            num = float(input(valor))
        except (ValueError, TypeError):
            print('\033[31mERRO: por favor digite um número real.\033[m')
            continue
        except (KeyboardInterrupt):
            print('\n\033[31mEntrada de dados interrompida.\033[m')
            return 0
        else:
            return num


numero = inteiro('Digite um número inteiro: ')
numero2 = real('Digite um número real: ')
print(f'O valor digitado inteiro fio {numero} e o real foi {numero2}')