import re

frase = 'Olha só que, coisa interessante'

lista_palavras = frase.split()
print(lista_palavras)

lista_palavras_virgula = frase.split(',')
print(lista_palavras_virgula)

for index, palavra in enumerate(lista_palavras_virgula):
    print(lista_palavras_virgula[index].strip())

lista_quebrada = ['Oi', 'Aislan', 'Seja', 'Bem', 'Vindo']

lista_unida = '$'.join(lista_quebrada)
print(lista_unida)


cpf_formatado = '012.789.879-12'

cpf = cpf_formatado \
    .replace('.', '') \
    .replace('-','') \
    .replace(' ', '')
print(cpf)

cpf2 = re.sub(
    r'[^0-9]',
    '',
    cpf)
print(cpf2)