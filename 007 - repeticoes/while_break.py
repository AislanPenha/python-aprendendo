# Loop infinito -> Quando um código não tem fim

condicao = True

while condicao:
    print('Dentro do loop infinito')
    resposta = input('Quer sair? [s]im: e [sair] para sair: ')
    if resposta == 's':
        condicao = False
        print('Saindo do loop infinito')
        
    if resposta == 'sair':
        print('Saindo do loop infinito')
        break