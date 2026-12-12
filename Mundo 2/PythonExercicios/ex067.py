while True:
  num = int(input('Quer ver a tabuada de qual número? (negativo para sair): '))

  if num < 0:
    break

  print('-' * 30)
  multiplicador = 1
  while multiplicador <= 10:
    print(f'{num} x {multiplicador} = {num * multiplicador}')
    multiplicador += 1
  print('-' * 30)

print('Programa encerrado.')
