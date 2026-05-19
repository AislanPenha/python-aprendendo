# Iterável -> str, range, etc (tem um método __iter__ que me entrega um iterador)
# Iterador -> quem sabe entregar um valor por vez quando solicitado
# next -> me entregue o próximo valor
# iter -> me entregue um iterador

# texto = 'Luiz' # iterável
# iterador = iter(texto) # 'Luiz'.__iter__()[dunder] -> iterador
# print(iterador) # <str_iterator object at 0x7f8c9c3e5d30>
# print(next(iterador)) # L
# print(next(iterador)) # u
# print(next(iterador)) # i
# print(next(iterador)) # z
# print(next(iterador)) # StopIteration -> erro, não tem mais o que entregar


texto = 'Aislan'
iterador = iter(texto) 

while True:
    try:
        letra = next(iterador)
        print(letra)
    except StopIteration:
        break