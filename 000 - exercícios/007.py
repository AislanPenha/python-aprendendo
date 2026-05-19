import os

palavra_secreta = "pythpn"

letras_acertadas = ''
numero_tentativas = 0

while True:
    numero_tentativas += 1

    letra_digitada = input('Digite uma letra: ').lower()

    if len(letra_digitada) > 1:
        print('Digite apenas uma letra')
        continue

    if letra_digitada in palavra_secreta:
        letras_acertadas += letra_digitada

    palavra_formatada = ''

    for letra_acertada in palavra_secreta:
        if letra_acertada in letras_acertadas:
            palavra_formatada += letra_acertada
        else:
            palavra_formatada += '*'

    if palavra_formatada == palavra_secreta:
        os.system("clear")
        print("VOCÊ GANHOU")
        print("Tentativas", numero_tentativas)
        break

    print("Palavra formada:", palavra_formatada)
  