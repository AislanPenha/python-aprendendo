"""
    Funções de primeira classe
    First class function
    As funções pode ser tratadas como qualquer outra coisa

    Academicamente, os termos Higher Order Functions e First-Class Functions têm significados diferentes.

    Higher Order Functions - Funções que podem receber e/ou retornar outras funções

    First-Class Functions - Funções que são tratadas como outros tipos de dados comuns (strings, inteiros, etc...)

    Não faria muita diferença no seu código, mas penso que deveria lhe informar isso.

    Observação: esses termos podem ser diferentes e ainda refletir o mesmo significado.
"""

def saudacao(msg):
    return msg

def executa_funcao(funcao ,msg):
    return funcao(msg)

saudacao2 = saudacao
v = executa_funcao(saudacao2, 'Bom dia')

print(v)