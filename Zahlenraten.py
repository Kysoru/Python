def raten():
    while True:
        try:
            eingabe = int(input("Bitte gib eine Zahl zwischen 0 und 100 ein: "))
            if eingabe >= 0 and eingabe <= 100:
                return eingabe
            else:
                print("Die zahl liegt nicht im Bereich")
        except ValueError:
            print("Das war keine Zahl")



def spiel():
    import random
    zahl = int(random.randint(0, 100))
    print(zahl)
    eingabe = raten()
    versuche = 1

    while True:
        if versuche <= 7:
            if eingabe > zahl:
                print("Zahl ist kleiner")
                eingabe = raten()
                versuche += 1

            elif eingabe < zahl:
                print("zahl ist größer")
                eingabe = raten()
                versuche += 1

            elif eingabe == zahl:
                print("HGW die Zahl ist: ", zahl, "geschafft in: ", versuche, "Versuchen")
                break

            else:
                print("Mehr als sieben versuche, leider verloren")
                break

while True:
    spiel()
    while True:
            frage_weiterspielen = input("Noch ein Spiel?").lower()
            if frage_weiterspielen == "ja" or frage_weiterspielen == "nein":
                break
            print("Kein Ja oder Nein")
            if frage_weiterspielen == "nein":
                print("Auf Wiedersehen")
                break
              
    

    
        