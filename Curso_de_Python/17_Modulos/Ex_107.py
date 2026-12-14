from utilidade import moeda, dados
from utilidade.dados import validar_numeros

preco = validar_numeros('Digite o preço: R$')
moeda.resumo(preco, 20, 12)