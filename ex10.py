
frase = input("Introdueix una frase: ")

paraules = frase.split()

comptador = {}
for paraula in paraules:
    if paraula in comptador:
        comptador[paraula] += 1
    else:
        comptador[paraula] = 1

print(comptador)
