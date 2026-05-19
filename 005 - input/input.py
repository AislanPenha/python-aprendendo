nome = input("Qual é o seu nome? ")

print("Olá, " + nome + "!")

numero_1 = input("\n\nDigite um número: ")
numero_2 = input("Digite outro número: ")

int_numero_1 = int(numero_1)
int_numero_2 = int(numero_2)

print(f"A soma dos números é: {numero_1 + numero_2}")
print(f"A soma dos números é: {int_numero_1 + int_numero_2}")

if numero_1 > numero_2:
    print(f"{numero_1} é maior que {numero_2}")
else:
    print(f"{numero_2} é maior que {numero_1}")