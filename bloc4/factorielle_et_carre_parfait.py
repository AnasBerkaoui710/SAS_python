def factorielle(n):
    fact = 1
    for i in range(n,0,-1):
        fact = fact * i
    return fact

print(factorielle(5))


def est_carre_parfait(n):
    for i in range(n+1):
        if i*i==n:
            return True
        
        return False



print(est_carre_parfait(49))
print(est_carre_parfait(10))    
