# Double-precision floating-point format IEEE 754
from decimal import Decimal

numero_1 = 0.1
numero_2 = 0.7
numero_3 = numero_1 + numero_2
print(numero_3)
print(round(numero_3, 4))

print(f'{Decimal(str(numero_1)) + Decimal(str(numero_2))}')
