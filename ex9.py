list_num = [2, 7, 4, 2, 1, 6, 3, 7, 6, 10]

def ordenar_per_minim(llista):
    llista = llista.copy()
    resultat = []
    while llista:
        minim = min(llista)
        resultat.append(minim)
        llista.remove(minim)
    return resultat

print(ordenar_per_minim(list_num))

def insertion_sort(llista):
    llista = llista.copy()

    for i in range(1, len(llista)):
        actual = llista[i]
        j = i - 1

        while j >= 0 and actual < llista[j]:
            llista[j + 1] = llista[j]
            j -= 1

        llista[j + 1] = actual

    return llista

print(insertion_sort(list_num))

