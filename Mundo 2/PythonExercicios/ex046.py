# Mostra uma contagem regressiva de 10 a 0 com pausas de um segundo.

from time import sleep

for c in range(10, -1, -1):
  print(c)
  sleep(1)
print('Estouro de fogos')