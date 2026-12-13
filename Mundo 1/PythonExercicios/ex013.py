# Calcula o novo salário de um funcionário após um aumento de 15%.

n = float(input('Qual é o salário do funcionário? R$'))

s = n + (n*0.15)

print(f'Um funcionário que ganhava R${n:.2f}, com 15% de aumento, passa a receber R${s:.2f}')