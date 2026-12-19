import random

def hadami_cisla():
    tajne_cislo = random.randint(1, 100)
    pokusy = 0

    print("Myslím si číslo od 1 do 100. Zkus to uhodnout!")

    while True:
        vstup = input("Napiš nějaké číslo:")

        if not vstup.isdigit():
            print("Tohle není platné číslo. Zkus to znovu.")
            continue

        tip = int(vstup)
        pokusy += 1

        if tip < tajne_cislo:
            print("Zkus větší číslo")
        elif tip > tajne_cislo:
            print("Zkus menší číslo")
        else:
            print(f"Gratuluji! Uhodl jsi mé číslo {tajne_cislo} na {pokusy} pokusů")
            break

if __name__ == "__main__":
    hadami_cisla()
            
