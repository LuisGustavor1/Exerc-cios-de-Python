from math import radians, sin, cos, tan
angulo = float(input('Digite o valor do ângulo: '))
print('O ângulo de {} tem o SENO de {:.2f}'.format(angulo, sin(radians(angulo))))
print('O ângulo de {} tem o COSSENO de {:.2f}'.format(angulo, cos(radians(angulo))))
print('O ângulo de {} tem o TANGENTE de {:.2f}'.format(angulo, tan(radians(angulo))))
