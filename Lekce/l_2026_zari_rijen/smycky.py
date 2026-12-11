for i in range(1, 11):
    for x in range(1, i):
        print(f"Kontrolujici cislo {i} dělene (x)")
        if i % x == 0:
            break
        else:
            print(f"{i} je prvočíslo");