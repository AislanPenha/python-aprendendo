from pathlib import Path
print(Path(__file__))
print(Path(__file__).resolve().parent.parent)

# nome = input("Digite seu nome: ")
# idade = input("Digite sua idade: ")

# if idade and nome:
#     print(f'Seu nome é {nome}')
#     print(f'Seu nome invertido é {nome[::-1]}')
#     print(f'Seu nome contem espaçoes? {" " in nome}')
#     print(f'Seu nome tem {len(nome)} letras')
#     print(f'A primeira letra do seu nome é {nome[0]}')
#     print(f'A última letra do seu nome é {nome[-1]}')
# else:
#     print('Desculpe, você deixou campos vazios.')