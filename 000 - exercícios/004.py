nome = 'Aislan Bandeira'

contador = 0
nova_string = ''

while contador < len(nome):
    nova_string += f'*{nome[contador]}'
    contador += 1
nova_string += '*'
print(nova_string)
