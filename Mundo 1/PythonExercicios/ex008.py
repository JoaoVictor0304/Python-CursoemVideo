# Converte uma distância em metros para centímetros e milímetros.

m = float(input('Uma distância em metros: '))

cm = m * 100
mm = m * 1000

print(f'A medida de {m}m corresponde a {cm:.0f}cm e {mm:.0f}mm')