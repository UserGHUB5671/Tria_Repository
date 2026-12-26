jednotky = {
    # délka (v metrech)
    "mm": 0.001,
    "cm": 0.01,
    "m": 1,
    "km": 1000,

    # hmotnost (v kilogramech)
    "g": 0.001,
    "kg": 1, 
    "t": 1000,
}

z_jednotky = input("Z čeho převádíš: ").strip().lower()
hodnota = float(input("Zadej číslo: ").replace(",", "."))
na_jednotku = input("Na co převést: ").strip().lower()
if z_jednotky not in jednotky or na_jednotku not in jednotky:
  print("Neznámá jednotka.")
else:

  if (jednotky[z_jednotky] >= 1 and jednotky[na_jednotku] < 0.01) or (
      jednotky[z_jednotky] < 0.01 and jednotky[na_jednotku] >= 1
  ):
    print("Tohle spolu nejde převést.")
  else:
    vysledek = hodnota * jednotky[z_jednotky] / jednotky[na_jednotku]
    print(f"Výsledek: {vysledek:g}")
