volume = float(input("Volume en m³ : "))

if volume < 0:
    print("erreur")
elif volume<=6:
    prix=volume * 2
    print(f"À payer :{prix}")
elif volume<=20:
    prix = 6*2 + (volume-6)*5
    print(f"À payer :{prix}")
else:
    prix = 6*2 + 14*5 + (volume-20)*8
    print(f"À payer :{prix}")
