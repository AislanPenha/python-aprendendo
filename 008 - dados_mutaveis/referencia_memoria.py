lista_a = ['Luiz', 'Maria']

lista_b = lista_a

print(lista_b)
lista_a[1] = 'Valdirene'
print(lista_b)

lista_c = lista_a.copy()

print(lista_c)
lista_a[0] = 'Aislan'

print(lista_a, lista_c)