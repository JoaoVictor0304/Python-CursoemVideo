# Calcula o índice de massa corporal a partir do peso e da altura e informa a classificação.

'''Desenvolva uma lógica que leia o peso e a altura de uma pessoa, calcule seu IMC e mostre seu status, de acordo com a tabela abaixo:
- Abaixo de 18.5: Abaixo do peso.
- Entre 18.5 e 25: Peso ideal.
- 25 até 30: Sobrepeso.
- 30 até 40: Obesidade.
- Acima de 40 Obesidade mórbida.'''

peso = float(input('Seu peso? (Kg) '))
altura = float(input('Sua altura: (m) '))

imc = peso / (altura ** 2)

if imc < 18.5:
    print(f'Seu IMC é {imc:.1f}, ABAIXO DO PESO.')
elif imc >= 18.5 and imc <= 25:
    print(f'Seu IMC é {imc:.1f}, PESO IDEAL.')
elif imc > 25 and imc <= 30:
    print(f'Seu IMC é {imc:.1F}, SOBREPESO.')
elif imc > 30 and imc <= 40:
    print(f'Seu IMC é {imc:.1F}, OBESIDADE.')
else:
    print(f'Seu IMC é {imc:.1F}, OBESIDADE MÓRBIDA')
