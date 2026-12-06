def unesidane(poruka):
    while True:
        unesi = input(poruka).lower()
        if unesi == "da" or unesi == "ne":
            return unesi
        else:
            print("Ukucaj da ili ne")

pitanje = unesidane("Zelis ponovo? (da/ne): ")
if pitanje == "da":
    print("Idemo ponovo")
else:
    print("Doviđenja")

