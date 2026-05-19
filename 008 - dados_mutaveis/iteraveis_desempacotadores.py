
nomes = ['Maria', 'Helena', 'Luiza']

nome_1, nome_2, nome_3 = nomes # => nome_1, nome_2, nome_3 = ['Maria', 'Helena', 'Luiza']

print(nome_1, nome_2, nome_3)

_, nome_b, *resto, ultimo = ['Maria', 'Helena', 'Luiza', 'Adenilce']
print(nome_b, resto)

string = 'ABCDE'
print(*nomes, *string)

nova_lista = [
    ['Maria', 'Helena'],
    ['Elaine'],
    ['Luiz', 'João', 'Eduarda']
]
#desempacotando
print(*nova_lista, sep='\n')