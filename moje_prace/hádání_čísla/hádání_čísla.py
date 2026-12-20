# import random zapne modul pro práci s náhodnými čísly
import random


# def vytvoří funkci s názvem hadami_cisla, která obsahuje celou hru
def hadami_cisla():
  
  # random.randint(1, 100) vybere náhodné celé číslo od 1 do 100 a uloží ho do proměnné tajne_cislo
  tajne_cislo = random.randint(1, 100)
  pokusy = 0

  # print vypíše úvodní zprávu pro hráče
  print("Myslím si číslo od 1 do 100. Zkus to uhodnout!")

  # while True opakuje hádání pořád dokola, dokud hra neskončí příkazem break
  while True:

    # input nechá uživatele napsat odpověď a uloží ji jako text do proměnné vstup
    vstup = input("Napiš nějaké číslo:")

    # if not vstup.isdigit() zkontroluje, jestli napsaný text obsahuje jen číslice
    if not vstup.isdigit():
      
      # vypíše upozornění, když uživatel nenapsal platné číslo
      print("Tohle není platné číslo. Zkus to znovu.")
      
      # continue přeskočí zbytek opakování a vrátí se na další zadání čísla
      continue

    # int(vstup) převede text na celé číslo a uloží ho do proměnné tip
    tip = int(vstup)

    # pokusy += 1 přičte k počtu pokusů jedničku (stejné jako pokusy = pokusy + 1)
    pokusy += 1

    # if zkontroluje, jestli je tip menší než tajné číslo
    if tip < tajne_cislo:
      print("Zkus větší číslo")
    
    # elif zkontroluje další podmínku, jestli je tip větší než tajné číslo
    elif tip > tajne_cislo:
      print("Zkus menší číslo")
   
    # else proběhne ve chvíli, kdy se tip rovná tajnému číslu (uživatel uhodl)
    else:
      # f-řetězec vypíše text a doplní do něj tajné číslo i počet pokusů
      print(f"Gratuluji! Uhodl jsi mé číslo {tajne_cislo} na {pokusy} pokusů!!")
     
      # break ukončí smyčku while a hra skončí
      break


#zajistí, že se hra spustí při přímém spuštění tohoto souboru
if __name__ == "__main__":
  # zavolá funkci hadami_cisla() a tím hru spustí
  hadami_cisla()
