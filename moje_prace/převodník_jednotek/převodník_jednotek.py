# slovník převodních jednotek
jednotky = {
    # délka v metrech
    "mm": 0.001,
    # centimetr v metrech
    "cm": 0.01,
    # základní metr
    "m": 1,
    # kilometr v metrech
    "km": 1000,

    # hmotnost v kilogramech
    "g": 0.001,
    # základní kilogram
    "kg": 1,
    # tuna v kilogramech
    "t": 1000,
}

# vstupní jednotka malými písmeny
z_jednotky = input("Z čeho převádíš: ").strip().lower()
# číslo převedené na float
hodnota = float(input("Zadej číslo: ").replace(",", "."))
# cílová jednotka malými písmeny
na_jednotku = input("Na co převést: ").strip().lower()

# kontrola existence jednotek
if z_jednotky not in jednotky or na_jednotku not in jednotky:
    # hláška neznámé jednotky
    print("Neznámá jednotka.")
# platné jednotky
else:
    # blokace zakázaných převodů
    if (
        jednotky[z_jednotky] >= 1 and jednotky[na_jednotku] < 0.01
        or jednotky[z_jednotky] < 0.01 and jednotky[na_jednotku] >= 1
    ):
        # hláška nemožného převodu
        print("Tohle spolu nejde převést.")
    # povolený převod
    else:
        # výpočet převedené hodnoty
        vysledek = hodnota * jednotky[z_jednotky] / jednotky[na_jednotku]
        # výpis výsledku
        print(f"Výsledek: {vysledek:g}")