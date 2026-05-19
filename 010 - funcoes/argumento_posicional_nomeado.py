
def soma(x, y):
    print(f'{x=} {y=}', '|', 'x + y = ', x + y)

def multiplica_tres(x, y, z):
    print(f'{x=} {y=} {z=}', '|', 'x * y * z = ', x * y * z)

soma(1, 2) # posicional

soma(y=1,x=2) # nomeados

multiplica_tres(1, z=3, y=4) # a partir do nomeado deve manter até o fim