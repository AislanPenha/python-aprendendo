import os

lista = list()

while True:
    print('Selecione uma opção')
    escolha = input('[C]adastrar [L]istar [A]pagar: ').lower()
    os.system('clear')
    if escolha == 'l':
        if len(lista):
            for nome in lista:
                print(nome)
        else:
            print('Nada para listar')

    elif escolha == 'c':
        nome = input('Escreva o nome: ')
        lista.append(nome)
        print('Nome cadastrado com sucesso')

    elif escolha == 'a':
        if len(lista):
            print('LISTA DE NOMES')
            for index, valor in enumerate(lista):
                print(f"[{index}] para apagar {valor}")
            
            try:
                num = int(input('Qual nome deseja apagar? '))
                lista.pop(num)
            except IndexError:
                print('Não está na margem')
            except ValueError:
                print('Opção inválida')
        else:
            print('Nada para listar')
    else:
        print('Opção inválida')