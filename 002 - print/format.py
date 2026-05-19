a = 'A'
b = 'B'
c = 1.1

formato = 'a={0}, b={1}, c={2:.2f}'.format(a, b, c)

string = 'a={}, b={}, c={}'
formato2 = string.format(a, b, c)

formato3 = 'a={}, b={nome2}, c={nomec}'.format(
    a, # argumento posicional: a partir da variação todos a frente devem ser posicionais
    nome2=b, # parâmetro nomeado: a partir da variação todos a frente devem ser nomeados
    nomec=c
) 

print(formato)
print(formato2)
print(formato3)