from Cadastro.menu import *
from utilidade import dados


def arquivoExiste(arquivo):
    try:
        a = open(arquivo, 'rt')
        a.close()
    except FileNotFoundError:
        return False
    else:
        return True

def criarArquivo(arquivo):
    try:
        a = open(arquivo, 'wt+')
        a.close()
    except:
        print('Houve um ERRO na criação do arquivo!')
    else:
        print(f'Arquivo {arquivo} criado com sucesso!')

def lerArquivo(arquivo):
    try:
        a = open(arquivo, 'rt')
    except:
        print('Erro ao ler o arquivo!')
    else:
        titulo('Pessoas cadastradas')
        for linha in a:
            dados = linha.split(',')
            dados [1] = dados[1].replace('\n','')
            print(f'Nome: {dados[0]:<25} {dados[1]} Anos')
    finally:
        a.close()

def cadastrar(arquivo, nome='Desconhecido', idade=0):
    try:
        a = open(arquivo, 'at')
    except:
        print('Houve um ERRO na abertura do arquivo!')
    else:
        try:
            a.write(f'{nome},{idade}\n')
        except:
            print('Houve um ERRO na hora de escrever no arquivo!')
        else:
            print(f'Novo registro de {nome} adicionado com sucesso!')
            a.close()