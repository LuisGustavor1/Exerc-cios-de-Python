from time import sleep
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

def ajuda(com):
    titulo(f'Acessando o manual do comando \'{com}\'','azul')
    print(cores['amarelo_claro'], end='')
    help(com)
    print(cores['limpa'], end='')
    sleep(2)


def titulo(msg, cor='limpa'):
    extensao = len(msg) + 4
    print(cores[cor], end='')
    print('-' * extensao)
    print(msg.center(extensao))
    print('-' * extensao)
    print(cores['limpa'], end='')
    sleep(1)

comando = ''
while True:
    titulo('Sistema de ajuda PyHelp','verde_claro')
    comando = str(input('Função ou Biblioteca > ')).strip()
    if comando.upper() == 'FIM':
        break
    else:
        ajuda(comando)