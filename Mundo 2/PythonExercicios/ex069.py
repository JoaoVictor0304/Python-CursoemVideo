# Cadastra idades e sexos e conta pessoas acima de 18 anos, homens e mulheres abaixo de 20 anos.

mais_de_18 = 0
homens = 0
mulheres_menos_de_20 = 0

while True:
  print('\nCADASTRO DE PESSOA')
  idade = int(input('Idade: '))
  while idade < 0:
    idade = int(input('Idade inválida. Digite uma idade maior ou igual a 0: '))

  sexo = input('Sexo [M/F]: ').strip().upper()
  while sexo not in ('M', 'F'):
    sexo = input('Valor inválido. Digite M ou F: ').strip().upper()

  if idade > 18:
    mais_de_18 += 1
  if sexo == 'M':
    homens += 1
  if sexo == 'F' and idade < 20:
    mulheres_menos_de_20 += 1

  continuar = input('Quer continuar? [S/N]: ').strip().upper()
  while continuar not in ('S', 'N'):
    continuar = input('Valor inválido. Quer continuar? [S/N]: ').strip().upper()

  if continuar == 'N':
    break

print(f'Pessoas com mais de 18 anos: {mais_de_18}')
print(f'Homens cadastrados: {homens}')
print(f'Mulheres com menos de 20 anos: {mulheres_menos_de_20}')
