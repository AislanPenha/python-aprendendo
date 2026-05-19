
while True:
    numero_1 = input('Digite um número: ')
    numero_2 = input('Digite outro número: ')
    operador = input('Digite um operador (+, -, *, /): ')

    numero_1_float = 0
    numero_2_float = 0

    numeros_validos = None
    operadores_validos = '+-*/'

    try:
        numero_1_float = float(numero_1)
        numero_2_float = float(numero_2)
        numeros_validos = True

    except:
        numeros_validos = None

    if numeros_validos is None:
        print('Um ou ambos os números digitados são inválidos.')
        continue

    if operador not in operadores_validos:
        print('Operador inválido.')
        continue

    if len(operador) > 1:
        print('Digite apenas um operador.')
        continue

    if operador == '+':
        print(f'{numero_1_float} + {numero_2_float} = {numero_1_float + numero_2_float}')
    elif operador == '-':
        print(f'{numero_1_float} - {numero_2_float} = {numero_1_float - numero_2_float}')
    elif operador == '*':
        print(f'{numero_1_float} * {numero_2_float} = {numero_1_float * numero_2_float}')
    elif operador == '/':
        if numero_2_float == 0:
            print('Não é possível dividir por zero.')
            continue
        print(f'{numero_1_float} / {numero_2_float} = {numero_1_float / numero_2_float}')
    #sair = input('Deseja sair? [s]im: ')
    #sair = sair.lower()
    #sair = sair.startswith('s')
    sair = input('Deseja sair? [s]im: ').lower().startswith('s')
    if sair:
        break