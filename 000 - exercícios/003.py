hora = input('Digite a hora (0-23): ')

try:
    hora_int = int(hora)
    if 0 <= hora_int < 12:
        print('Bom dia!')
    elif 12 <= hora_int < 18:
        print('Boa tarde!')
    elif 18 <= hora_int < 24:
        print('Boa noite!')
    else:
        print('Hora inválida. Por favor, digite um número entre 0 e 23.')
except:
    print('Entrada inválida. Por favor, digite apenas números.')