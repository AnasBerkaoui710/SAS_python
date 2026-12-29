achat = input("Entrer l élément à acheter: ")
prix = float(input("entre son prix:"))
quantite = int(input("entrer la quantite: "))
remise = float(input("entrer la remise en %: "))

print(f"{quantite} x {achat}")

total = quantite * prix

print(f"Total : {total}")

remise = total * remise / 100

print(f"Remise : {remise}")

print(f"A payer : {total - remise}")