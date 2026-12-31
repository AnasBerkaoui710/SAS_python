hauteur = int(input("Hauteur : "))

for i in range(hauteur):
    print(" " * (hauteur - i - 1) + "*" * (2 * i + 1))

