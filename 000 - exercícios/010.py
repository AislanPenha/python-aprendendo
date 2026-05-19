import sys

cpf = '111'
cpf_parcial = cpf[:-2]
if cpf[0] * len(cpf) == cpf:
    print('CPF inválido!')
    sys.exit()

contador = 10
soma = 0
for numero in cpf_parcial:
    soma += int(numero) * contador
    contador -= 1
resto = (soma * 10) % 11
resto = resto if resto < 10 else 0

cpf_parcial = cpf_parcial + str(resto)
contador = 11
soma = 0
for numero in cpf_parcial:
    soma += int(numero) * contador
    contador -= 1
resto = (soma * 10) % 11
resto = resto if resto < 10 else 0


cpf_parcial = cpf_parcial + str(resto)


print(cpf_parcial)
