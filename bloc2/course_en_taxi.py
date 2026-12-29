prix_compteur = float(input("prix au compteur: "))
heure = float(input("Heure (0 à 23) : "))

if prix_compteur < 0 or heure<0 or heure>23:
    print("erreur")
else:
    if heure >= 20 or heure < 6:
        final_price = prix_compteur + prix_compteur * 0.5
        print(f"À payer : {final_price:.2f} ")
    else:
        print(f"À payer : {prix_compteur:.2f} ")







