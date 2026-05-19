# Operação ternária (condicional de uma linha)
# <valor> if <condicao> else <outro valor>
condicao = 10 != 10
variavel = 'Valor' if condicao else 'Outro valor'
print(variavel)

digito = 17
novo_digito = digito if digito < 10 else 0
print(novo_digito)