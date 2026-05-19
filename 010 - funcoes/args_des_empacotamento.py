# *args são tuplas e argumentos não nomeados

def soma(*args):
    total = 0
    print(args)
    for numero in args:
        total += numero
    return total

numeros = 1, 2, 3, 4

print(soma(1, 2, 3, 4))

print(soma(numeros)) # fica uma tupla em outra, quando usa variável