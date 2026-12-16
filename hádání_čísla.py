import random

def hadami_cisla():
    tajne_cislo = random.randint(1, 100)
    pokusy = 0

    print("Myslím si číslo od 1 do 100. Zkus to uhodnout!")

    while True:
        vstup = input("Zadej své číslo:...")