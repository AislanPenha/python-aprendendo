# Escopo significa o local onde aquele código pode atingir
# Pode ser global ou local
# call stack -> pilha de chamados
x = 1
y_global = 2

def escopo1():
    x = 100
    #global y_global
    y_global = 200
    print(f'x[escopo1] = {x}')
    print(f'y[escopo1] = {y_global}')
    def escopo2():
        x = 1000
        global y_global
        y_global = 2000
        print(f'x[escopo2] = {x}')
        print(f'y[escopo2] = {y_global}')
    escopo2()

print(f'x[global] = {x}')
print(f'y[global] = {y_global}')
escopo1()

print(f'x[global_fim] = {x}')
print(f'y[global_fim] = {y_global}')