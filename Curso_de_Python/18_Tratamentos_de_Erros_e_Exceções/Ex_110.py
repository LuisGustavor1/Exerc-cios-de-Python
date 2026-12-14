from Cadastro.menu import *
from Cadastro.Arquivos import *
from time import sleep


arquivo = 'Cadastro/Arquivos/Dados_de_usuários.txt'

if not arquivoExiste(arquivo):
    criarArquivo(arquivo)


while True:
    resp = menu(['Ver pessoas cadastradas', 'Cadastrar pessoas', 'Sair do sistema'])
    if resp == 1:
        # Opção de lista o conteúdo de um arquivo!
        lerArquivo(arquivo)
    elif resp == 2:
        # Opção de cadastrar de pessoas!
        titulo('NOVO CADASTRO')
        nome = str(input('Nome: '))
        idade = inteiro('Idade: ')
        cadastrar(arquivo, nome, idade)

    elif resp == 3:
        titulo('Sair do sistema')
        break
    else:
        print(print('\033[31mERRO! Digite um opção válida!\033[m'))
    sleep(2)