# Calcula um aumento salarial de 15% até R$ 1250 e de 10% acima desse valor.

salario = float(input('Qual o salário do funcionário? R$'))

if salario <= 1250:
    aumento = salario + salario * 0.15
else:
    aumento = salario + salario * 0.1
print(f'Quem ganhava R${salario:.2f} passa a ganhar R${aumento:.2f} agora.')
