velocida = float(input('Qual é a velocidade do carro? '))
if velocida > 80:
   print('Você foi multado!')
   multa = (velocida - 80) * 7
   print('R$ {:.2f}'.format(multa))
print('Tenha um bom dia! Dirija com segurança!')
