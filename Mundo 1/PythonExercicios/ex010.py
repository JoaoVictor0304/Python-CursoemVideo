# Converte um valor em reais para dólares usando a cotação definida no programa.

real = float(input('Quanto dinheiro você tem na carteira? R$'))

dolar = real / 4.91

print(f'Com R${real:.2f} você pode comprar US${dolar:.2f}')