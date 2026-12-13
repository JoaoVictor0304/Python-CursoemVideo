# Lê um número e mostra seu dobro, seu triplo e sua raiz quadrada.

n = int(input('Digite um número: '))

print(f'O dobro de {n} vale {n*2}. \nO triplo de {n} vale {n*3}. \nA raiz de {n} é igual a {pow(n, (1/2)):.2f}.')