nome = 'Aislan'
altura = 1.65
peso = 78
imc = peso / (altura ** 2)
imc = 1231231213213213
linha_1 = f'{nome} tem {altura:.2f}m de altura'
linha_2 = f'pesa {peso}kg e seu IMC é {imc:.2f}'

print(linha_1)
print(linha_2)

print(100*'-')

variavel = 'ABC'
print(f'{variavel}')
print(f'{variavel:>10}')  # Alinhado a direita
print(f'{variavel:#<10}')  # Alinhado a esquerda com padding de #
print(f'{variavel:$^10}')  # Centralizado com padding de $

print(f'{1000.487654321:0=+15,.2f}')  # Formata o número com 2 casas decimais

# Conversion flags
# !r -> repr()
# !s -> str()
# !a -> ascii()
variavel = 'XYZ'
print(f'{variavel!r}')
print(f'{variavel!s}')
print(f'{variavel!a}')