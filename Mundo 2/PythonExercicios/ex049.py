# Lê um número inteiro e mostra sua tabuada de 0 a 10 usando for.

v = int(input('Digite o número que deja saber a tabuada: '))

for c in range(0, 11):
  t = v * c
  print('{} x {}: {}'.format(v, c, t))
  