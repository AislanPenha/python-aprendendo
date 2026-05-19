# Interpolação básica de strings
# s - string
# d e i - inteiro
# f - float
# x e X - hexadecimal
# .2f - float com 2 casas decimais
# %s - string
# %d - inteiro
# %f - float
# % - operador de formatação

nome = "Alice"
idade = 30
altura = 1.75

variavel = "Meu nome é %s tenho %d anos e minha altura é %.2f metros." % (nome, idade, altura)

print(variavel) 
print("O hexadecimal de 255 é %08x." % 255)