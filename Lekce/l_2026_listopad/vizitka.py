#Vizitka

jmeno = input("Zadejte své jméno: ").strip().upper()                    # strip() odstraní mezery
prijmeni = input("Zadejte své příjmení: ").strip().upper()              # upper() přepíše na velká písmena
trida = input("Zadejte svou třídu: ").upper()
cele_jmeno_velke = f"{jmeno.upper()} {prijmeni}".upper()
login = f"{prijmeni.lower()}.{jmeno.lower()}"
email = f"{login}@TRIA.cz"
pocet_pismen = len(jmeno )+len(prijmeni)

#vykreslení vizitky
cara = "-" * 40

print(f"\n{cara}")
print (f"{"šKOLNÍ VIZITKA":^40}")                                          # ^ = Altgr + 94
print(f"{cara}") 
print(f'{"Jméno a příjmení:":<20}{cele_jmeno_velke:>20}')                  # ' =Altgr + 39
print(f'{"Třída:":<20}{trida:>20}')                                       
print(f'{"Login:":<20}{login:>20}') 
print(f'{"Email:":<20}{email:>20}')
print(f'{"Počet písmen:":<20}{pocet_pismen:>20}')
print(f"{cara}")


