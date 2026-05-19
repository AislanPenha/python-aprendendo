contador = 0

while True:
    contador += 1

    if contador % 2 == 1:
        continue

    if contador < 15 and contador > 10:
        print('Pulei o número', contador)

    if contador == 30:
        break
     
    print(contador)