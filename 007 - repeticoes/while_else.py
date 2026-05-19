string = 'Valorqualquer'

i = 0

while i < len(string):
    print(string[i], end=' ')
    # se haver um break, o else não é executado
    if string[i] == ' ':
        break
    i += 1
else:    print('Não encontrei espaços em branco')

print('\nFim')