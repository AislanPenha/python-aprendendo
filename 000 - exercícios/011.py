
def multiplicar(*args):
    total = 1
    for numero in args:
        total *= numero
    return total

def par_impar(numero):
    return "PAR" if numero % 2 == 0 else "ÍMPAR"


print(multiplicar(1, 2,3,3,10))
print(par_impar(7))