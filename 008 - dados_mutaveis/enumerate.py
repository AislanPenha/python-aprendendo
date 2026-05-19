
lista = ['Maria', 'Helena', 'Luiza']

lista_enumerada = enumerate(lista)


for index, nome in lista_enumerada:
    print(index, nome)

for index, nome in lista_enumerada:
    print(index, nome, 4)

for index, nome in enumerate(lista):
    print(index, nome, lista[index], 'correta')

for index, nome in enumerate(lista):
    print(index, nome, 'pode repetir')