# Recherche dichotomique itérative
def dico_iteratif(T, x):
    gauche, droite = 0, len(T) - 1
    while gauche <= droite:
        milieu = (gauche + droite) // 2
        if T[milieu] == x:
            return milieu
        elif x < T[milieu]:
            droite = milieu - 1
        else:
            gauche = milieu + 1
    return -1

#Recherche dichotomique récursive
def dico_recursif(T, x, gauche, droite):
    if gauche > droite:
        return -1

    m = (gauche + droite) // 2

    if T[m] == x:
        return m
    elif x < T[m]:
        return dico_recursif(T, x, gauche, m-1)
    else:
        return dico_recursif(T, x, m+1, droite)


#programme principal
T = [1, 3, 5, 7, 9, 11, 13, 15]

print("Le tableau est :", T)

x = int(input("Entrez la valeur à chercher : "))

result1 = dico_iteratif(T, x)
result2 = dico_recursif(T, x, 0, len(T)-1)


if result1 != -1:
    print("Recherche itérative : élément trouvé à l'indice", result1)
else:
    print("Recherche itérative : élément non trouvé")

if result2 != -1:
    print("Recherche récursive : élément trouvé à l'indice", result2)
else:
    print("Recherche récursive : élément non trouvé")



