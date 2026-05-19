numero = input('Digite um número: ')

if numero.isdigit():
    numero_int = int(numero)
    if numero_int % 2 == 0:
        print(f'O número {numero_int} é par.')
    else:
        print(f'O número {numero_int} é ímpar.')
else:
    print('Entrada inválida. Por favor, digite um número inteiro.')