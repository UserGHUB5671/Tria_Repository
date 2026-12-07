python_devs = ("Grace", "Bob", "Ivan", "David", "Eve")
java_devs = ("Frank", "Grace", "Heidi", "Ivan", "Judy")

vcsichni_devs = python_devs + java_devs
print("Všichni vývojáři (sjednocení):", vcsichni_devs)


polygot_devs = python_devs + java_devs
print("Vývojáři, kteří ovládají více jazyků (průnik):", polygot_devs)

vsichni_devs = python_devs - java_devs
print("Vývojáři, kteří ovládají pouze Python (rozdíl):", vsichni_devs)