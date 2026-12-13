# Cadastra produtos e mostra o total gasto, quantos custam mais de R$ 1000 e o produto mais barato.

total = 0
mais_de_1000 = 0
quantidade = 0
menor_preco = 0
produto_mais_barato = ''

while True:
  nome = input('Nome do produto: ').strip()
  while nome == '':
    nome = input('Digite o nome do produto: ').strip()

  preco = float(input('Preço: R$ ').replace(',', '.'))
  while preco < 0:
    preco = float(input('Digite um preço maior ou igual a 0: R$ ').replace(',', '.'))

  total += preco
  quantidade += 1

  if preco > 1000:
    mais_de_1000 += 1

  if quantidade == 1 or preco < menor_preco:
    menor_preco = preco
    produto_mais_barato = nome

  continuar = input('Quer continuar? [S/N]: ').strip().upper()
  while continuar not in ('S', 'N'):
    continuar = input('Valor inválido. Quer continuar? [S/N]: ').strip().upper()

  if continuar == 'N':
    break

print(f'Total gasto na compra: R$ {total:.2f}')
print(f'Produtos que custam mais de R$ 1000.00: {mais_de_1000}')
print(f'Produto mais barato: {produto_mais_barato}, custando R$ {menor_preco:.2f}')
