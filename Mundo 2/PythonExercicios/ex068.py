# Joga par ou ímpar contra o computador até a primeira derrota e conta as vitórias consecutivas.

from random import randint

vitorias = 0

print('Vamos jogar PAR ou ÍMPAR!')

while True:
  jogador = int(input('Digite um número de 0 a 10: '))
  while jogador < 0 or jogador > 10:
    jogador = int(input('Valor inválido. Digite um número de 0 a 10: '))

  escolha = input('Par ou ímpar? [P/I]: ').strip().upper()
  while escolha not in ('P', 'I'):
    escolha = input('Opção inválida. Digite P para par ou I para ímpar: ').strip().upper()

  computador = randint(0, 10)
  soma = jogador + computador
  resultado = 'P' if soma % 2 == 0 else 'I'

  print(f'Você jogou {jogador} e o computador jogou {computador}.')
  print(f'A soma foi {soma}: {"PAR" if resultado == "P" else "ÍMPAR"}.')

  if escolha == resultado:
    vitorias += 1
    print('Você venceu! Vamos jogar novamente.\n')
  else:
    print('Você perdeu!')
    break

print(f'Fim de jogo! Você conquistou {vitorias} vitória(s) consecutiva(s).')
