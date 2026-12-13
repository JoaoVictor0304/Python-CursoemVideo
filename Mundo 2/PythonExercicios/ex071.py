# Simula um saque e informa a quantidade de cédulas de R$ 50, R$ 20, R$ 10 e R$ 1 entregues.

print('CAIXA ELETRÔNICO')
valor = int(input('Qual valor deseja sacar? R$ '))

while valor <= 0:
  valor = int(input('Digite um valor inteiro maior que 0: R$ '))

restante = valor
cedula = 50
quantidade = 0

while True:
  if restante >= cedula:
    restante -= cedula
    quantidade += 1
  else:
    if quantidade > 0:
      print(f'{quantidade} cédula(s) de R$ {cedula}')

    if restante == 0:
      break

    if cedula == 50:
      cedula = 20
    elif cedula == 20:
      cedula = 10
    else:
      cedula = 1

    quantidade = 0

print(f'Saque de R$ {valor} realizado com sucesso.')
