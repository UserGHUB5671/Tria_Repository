import random

velikost = 10
pole = [random.randint(1, 100) for _ in range(velikost)]
print("Náhodné čísla:", pole)

for i in range(velikost -1,0,-1):
    for j in range(i):
        if pole[j] > pole[j + 1]:
            pole[j], pole[j + 1] = pole[j + 1], pole[j]

print("Seřazená čísla:", pole)