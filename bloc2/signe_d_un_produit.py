number1 = float(input("entre le premier nombre: "))
number2 = float(input("entre le deuxième nombre: "))

if number1 > 0 and number2 > 0:
    print("produit positif")
elif number1 < 0 and number2 > 0:
    print("produit negatif")
elif number1 > 0 and number2 < 0:
    print("produit negatif")
elif number1 < 0 and number2 < 0:
    print("produit positif")
else:
    print("produit nul")