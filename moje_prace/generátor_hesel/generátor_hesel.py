import secrets
import string

# povolená znaky
znaky = string.ascii_letters + string.digits + "!@#$%&*"

# Zadání délku hesla
delka = int(input("Zadej délku hesla: "))

# Prázdné počáteční heslo
heslo = ""

# Opakovat podle délky
for _ in range(delka):

    # Přidat náhodný znak
    heslo += secrets.choice(znaky)

# Prázdný řádek navíc
print()

# Vypíše hotové heslo
print("Vygenerované heslo:", heslo)