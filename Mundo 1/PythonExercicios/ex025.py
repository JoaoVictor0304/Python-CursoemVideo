# Lê um nome completo e verifica se ele contém Silva.

nome = str(input('Qual é o seu nome completo? ')).strip()

nome2 = 'silva' in nome.lower()

print(f'Seu nome tem Silva? {nome2}')
