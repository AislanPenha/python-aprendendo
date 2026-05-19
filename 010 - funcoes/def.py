
# nome e idade (parâmetros) e os valores são arugmentos
# por padrão as funçoes retornan None
def imprimir(nome, idade):
    print(f'Seu nome é {nome} e tem {idade} anos')

def saudacao(nome='Sem nome'):
    print(f'Olá, {nome}')

imprimir('Aislan', 31)

print(saudacao())

def multiplo_de(numero, multiplo):
    resultado = numero % multiplo == 0
    print(f'{numero} é múltiplo de {multiplo}?', end=' ')
    print(resultado)
 
 
multiplo_de(16, 8)
multiplo_de(15, 3)
multiplo_de(10, 2)