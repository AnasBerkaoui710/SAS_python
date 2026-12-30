count=0

while True:
    
    guess = int(input("Ton nombre :"))
    count += 1

    if guess>37:
        print("Trop grand")
        
    elif guess<37:
        print("Trop petit")
        
    else:
        print(f"Bravo, trouvé en {count} essais")
        break


