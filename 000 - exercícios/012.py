
def multiplicador(mult):
    def func(valor):
        return valor * mult
    
    return func


dobra = multiplicador(2)
tripla = multiplicador(3)
quadra = multiplicador(4)

print(dobra(5))
print(tripla(5))
print(quadra(5))