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

