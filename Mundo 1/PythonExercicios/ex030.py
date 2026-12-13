# Lê um número inteiro e informa se ele é par ou ímpar.

num = int(input('Digite um número inteiro: '))

par = num % 2

if par == 0:
    print(f'O número {num} é PAR!')
else:
    print(f'O número {num} é ÍMPAR!')
