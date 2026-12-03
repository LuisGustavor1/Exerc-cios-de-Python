Largura = float(input('Qual a largura da parede em metros: '))
Altura = float(input('Qual a altura da parede em metros: '))
area = Largura * Altura
litro = area / 2
print('Sua parede tem a dimensão de {:.2f} x {:.2f} e sua área é de {:.2f}m².'.format(Largura, Altura, area))
print('Para pintar essa parede, você precisará de {:.2f}l de tinta.'.format(litro))