# Usa while e break para ler inteiros até 999 e mostrar a quantidade e a soma sem incluir o 999.

cont = 0
soma = 0

while True:
  num = int(input('Digite um número inteiro (999 para sair): '))

  if num == 999:
    break

  cont += 1
  soma += num

print(f'Você digitou {cont} números e a soma entre eles foi {soma}.')
