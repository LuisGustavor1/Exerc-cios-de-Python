cores = {
    'limpa': '\033[m',
    'preto': '\033[0;30m',
    'vermelho': '\033[0;31m',
    'verde': '\033[0;32m',
    'amarelo': '\033[0;33m',
    'azul': '\033[0;34m',
    'magenta': '\033[0;35m',
    'ciano': '\033[0;36m',
    'branco': '\033[0;37m',
    'cinza': '\033[1;30m',
    'vermelho_claro': '\033[1;31m',
    'verde_claro': '\033[1;32m',
    'amarelo_claro': '\033[1;33m',
    'azul_claro': '\033[1;34m',
    'magenta_claro': '\033[1;35m',
    'ciano_claro': '\033[1;36m',
    'branco_brilhante': '\033[1;37m',
}

def linha(tam = 42):
    print( cores['verde_claro'], '-' * tam ,cores['limpa'])


def titulo(texto):

    linha()
    print(cores['verde'],texto.center(42),cores['limpa'])
    linha()

def inteiro(valor):
    while True:
        try:
            num = int(input(valor))
        except (ValueError, TypeError):
            print(cores['vermelho'],'ERRO: por favor digite um número inteiro.',cores['limpa'])
            continue
        except (KeyboardInterrupt):
            print(cores['vermelho'],'\nEntrada de dados interrompida.',cores['limpa'])
            return 0
        else:
            return num


def menu(lista):
    titulo('MENU DE DADOS')
    cont = 1
    for item in lista:
        print(cores['amarelo'],f'{cont} - ',cores['azul'],f'{item}',cores['limpa'])
        cont += 1
    linha()
    opcao = inteiro('Sua opção: ')
    return opcao
