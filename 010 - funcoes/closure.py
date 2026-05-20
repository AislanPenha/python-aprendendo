# Fechamento

def criar_saudacao(msg, nome):

    def saudar():
        return f'{msg}, {nome}'
    
    return saudar


s1 = criar_saudacao('Bom dia', 'Aislan')
s2 = criar_saudacao('Boa noite', 'Rômulo')

print(s1)   # sem closure
print(s2()) # com closure


def criar_saudacao2(msg):

    def saudar(nome):
        return f'{msg}, {nome}'
    
    return saudar


falar_boa_tarde = criar_saudacao2('Boa tarde')


print(falar_boa_tarde('Jardson'))

