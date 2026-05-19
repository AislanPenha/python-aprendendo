# range -> range(inicio, parada, passo) (start, stop, step em inglês)

numeros_1 = range(10) # range(0, 10) -> range(inicio, parada)
numeros_2 = range(5, 10) # range(inicio, parada)
numeros_3 = range(1, 10, 2) # range(inicio, parada, passo)

for numero in numeros_1:
    print(numero, end=' ')
print()

for numero in numeros_2:
    print(numero, end=' ')
print()

for numero in numeros_3:
    print(numero, end=' ')
print()


