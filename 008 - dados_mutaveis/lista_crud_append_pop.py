
lista = [10, 20, 30, 40]
lista[2] = 300

print(lista)

del lista[1] # Evite porque mexe em toda a lista e pode demorar seu sistema
print(lista)

lista.append(50) # Adiciona um no final
lista.append(100)
print(lista)

ultimo_valor = lista.pop() # Remove o último e reorna ele
print(lista, ultimo_valor)

indice_valor = lista.pop(2) # Remove o 3º e retorna ele
print(lista, indice_valor)