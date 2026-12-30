nombre = int(input("N: "))

if nombre < 0:
    print("erreur")
else:
    somme=0
    count=0

    while count<=nombre:
        somme = somme + count
        count = count + 1

    print(f"Somme : {somme}")
