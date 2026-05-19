frase = 'O Phyton é uma linguagem de programação '\
    'multiparadigma. '\
    'Python foi criado por Guido van Rossum.a'

contador = 0
mais_caracter = '0'
mais_vezes = 0
while contador < len(frase):
    letra = frase[contador]
    
    if letra == ' ':
        contador += 1
        continue
    if frase.count(letra) > mais_vezes:
        mais_caracter = letra
        mais_vezes = frase.count(letra)

    contador += 1
print(f'A letra que mais aparece é "{mais_caracter}" com {mais_vezes} vezes.')
    