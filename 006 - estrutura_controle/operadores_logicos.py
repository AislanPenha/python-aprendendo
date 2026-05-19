# Operadores lógicos
# and (e), or (ou), not (não)
# and: Retorna True se ambos os operandos forem verdadeiros
print(True and True)   # True
print(True and False)  # False
print(False and True)  # False
print(False and False) # False 
# or: Retorna True se pelo menos um dos operandos for verdadeiro
print(True or True)    # True
print(True or False)   # True
print(False or True)   # True
print(False or False)  # False
# not: Retorna o valor oposto do operando
print(not True)  # False
print(not False) # True
# Falsey values (valores falsos)
# Em Python, os seguintes valores são considerados falsos:
# 0 0.0 0j '' [] () {} None False
# None usado para representar a ausência de valor ou um valor nulo

entrada = input('[E]ntrar ou [S]air? ')
senha_digitada = input('Digite a senha: ')

senha_correta = '123456'

if (entrada == 'E' or entrada == 'e') and senha_digitada == senha_correta:
    print('Bem-vindo!')
else:
    print('Acesso negado!')
