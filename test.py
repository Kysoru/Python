
def auswahl():
    global preis
    global anzahl
    global kosten
    global pizza
    
    while True:
        
        try:
            auswahl = int(input( "\nWählen Sie ihre Pizza: "))>1
        except ValueError:
            print("Das war keine Zahl!")
            continue  
        if auswahl ==  1 :
            pizza = p1            
            break
        elif auswahl ==  2 :
            pizza = p2            
            break
        elif auswahl ==  3 :
            pizza = p3
            break
        else:
            print("Diese Pizza haben wir nicht")
        
    try:
        def_anzahl();

    except ValueError:
            print("Das war keine Zahl!")


def def_anzahl():
            global anzahl
            anzahl= float(input("\nWie viele " + pizza + " hätten Sie gerne? "))
            if anzahl < 0:
                print("Die Zahl muss positiv sein")
                


while True:
    
    auswahl(); 
    kosten=anzahl * int(preis1) + anzahl * int(preis2) + anzahl * int(preis3)

    nachfrage=input("Darf es noch etwas sein?")
    if nachfrage=="ja":
        auswahl();
        nachfrage=input("Darf es noch etwas sein?")
    if nachfrage=="nein":
        if kosten > 30:
            kosten_rabbat=round(kosten * 0.9)
            print("\nDa ihre Bestellung mehr als 30€ kostete erhalten sie 10% Rabbat.")
            print("\nDas kostet dann:", kosten_rabbat, "€")
            print("Vielen Dank für ihren kauf bei Hendriks Pizza")
        else:
            print("Das kostet dann:", kosten, "€")
            print("Vielen Dank für ihren kauf bei Hendriks Pizza")



































        versuche = 1
        print(zahl)
        eingabe = eingabe_raten()
        while True:
            if zahl > eingabe:
                print("\nDie Zahl ist größer\n")
                eingabe_raten()
                versuche += 1       

            if zahl < eingabe:
                print("\nDie Zahl ist kleiner\n")
                eingabe_raten()
                versuche += 1
            if zahl == eingabe:
                print("\nGlückwunsch, die Zahl ist: " , zahl)
                print("Anzahl Versuche: " , versuche)
                break

    














