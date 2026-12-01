import sys
def unesi_racunsku_operaciju(poruka):
    while True:
        operacija = input(poruka).lower()
        if operacija == "mnozenje" or operacija == "deljenje" or operacija == "sabiranje" or operacija == "oduzimanje" or operacija == "istorija":
            return operacija
        elif operacija == "ugasi":
            sys.exit()
        else:
            print("Morate uneti tacnu racunsku operaciju")
def unesi_broj(uneti):
    while True:
        try:
            broj = float(input(uneti))
            return broj
        except ValueError:
            print("Moras uneti broj, ne smes tekst!")
def racunanje(broj_jedan, operacija, broj_dva):
        if operacija == "mnozenje":
            return broj_jedan*broj_dva
        elif operacija == "deljenje":
            if broj_dva == 0:
                return None
            else:
                return broj_jedan/broj_dva
        elif operacija == "sabiranje":
            return broj_jedan+broj_dva
        elif operacija == "oduzimanje":
            return broj_jedan-broj_dva
istorija = []
while True:
    racunske_operacije = unesi_racunsku_operaciju("Odaberi racunsku operaciju(ugasi za gasenje kalkulatora): ")
    if racunske_operacije == "istorija":
        if not istorija:
            print("Morate prvo uneti brojeve i izracunati")
        else:
            for racun in istorija:
                print(f"{racun['prvi broj']} {racun['ime operacija']} {racun['drugi broj']} = {racun['rezultat']}")
            print(f"Ukupno racuna: {len(istorija)}")
        continue
    broj_jedan = unesi_broj("Koliko iznosi prvi broj: ")
    broj_dva = unesi_broj("Koliko iznosi drugi broj: ")
    racunica = racunanje(broj_jedan, racunske_operacije, broj_dva)
    if racunica is None:
        print("Broj dva ne sme biti 0")
    else:
        print(float(racunica))
        istorija.append({"prvi broj": broj_jedan, "ime operacija": racunske_operacije, "drugi broj": broj_dva, "rezultat": racunica})
    
    
