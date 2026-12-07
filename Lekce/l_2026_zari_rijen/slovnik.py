slovnik = {
    "hello": "ahoj",
    "goodbye": "na shledanou",
    "please": "prosím",
    "thank you": "děkuji",
    "yes": "ano",
    "no": "ne",
    "dog": "pes",
    "cat": "kočka",
    "house": "dům",
    "book": "kniha",
    "water": "voda",
    "friend": "kamarád",
}

print("Anglicko-český překladač")
print("Zadej anglické slovíčko, 'pridat' pro přidání vlastního slovíčka nebo 'konec' pro ukončení.")

while True:
    vstup = input("\nSlovíčko: ").strip().lower()

    if vstup == "konec":
        print("Ahoj!")
        break

    if vstup == "pridat":
        anglicky = input("Anglické slovíčko: ").strip().lower()
        cesky = input("Český překlad: ").strip()

        if anglicky and cesky:
            slovnik[anglicky] = cesky
            print(f"Přidáno: {anglicky} = {cesky}")
        else:
            print("Slovíčko ani překlad nesmí být prázdné.")
        continue

    if not vstup:
        print("Zadej nějaké slovíčko.")
    elif vstup in slovnik:
        print(f"Překlad: {slovnik[vstup]}")
    else:
        print("Tohle slovíčko ve slovníku není. Můžeš ho přidat příkazem 'pridat'.")