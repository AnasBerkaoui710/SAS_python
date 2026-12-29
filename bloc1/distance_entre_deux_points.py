import math

x1=int(input("Donne la valeur de x1: "))
y1=int(input("Donne la valeur de y1: "))
x2=int(input("Donne la valeur de x2: "))
y2=int(input("Donne la valeur de y2: "))

distance = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
print(distance)