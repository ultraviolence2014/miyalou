#appel de la bibliotheque "math" dediée au calculs mathematiques avancées
import math

#recuperation des inconnues x, y, z (a, b, c)
a = float(input("Entrez a : "))
b = float(input("Entrez b : "))
c = float(input("Entrez c : "))

#determination du determinant
delta = b**2 - 4 * a * c

#premiere condition
if delta < 0:
    print("L'eq admet l'ensemble vide!")

#seconde condition
elif delta > 0:
    print("L'eq admet deux racines distinctes !")
    x1 = (-b + math.sqrt(delta)) / (2 * a)
    x2 = (-b - math.sqrt(delta)) / (2 * a)
    print(f"Voici les resultat x1 = {x1}, x2 = {x2}")

#derniere condition
else:
    print("L'eq admet une solution unique")
    x1 = -b / (2 * a)
    print(f"la voici x1 = {x1}")