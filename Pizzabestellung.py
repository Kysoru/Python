print("\n\nHerzlich Willkommen bei Pizza Hendrik!")
print()
print("1 = Pizza Margherita: 8,50€")
print("2 = Pizza Salami: 9,50€")
print("3 = Pizza Schinken: 9,00€")

p1="Pizza Margherita"
p2="Pizza Salami"
p3="Pizza Schinken"

preis1 = float(8.5)
preis2 = float(9.5)
preis3 = float(9)

def frage_auswahl():
    global pizza
    global preis

    while True:
            try:
                auswahl = int(input( "\nWählen Sie ihre Pizza: "))
            except ValueError:
                print("Das war keine Zahl!")
                continue  
            if auswahl ==  1 :
                pizza = p1
                preis = preis1           
                break
            elif auswahl ==  2 :
                pizza = p2 
                preis = preis2            
                break
            elif auswahl ==  3 :
                pizza = p3
                preis = preis3
                break
            else:
                print("Diese Pizza haben wir nicht")

def frage_anzahl():
    while True:
        try:
            anzahl= int(input("\nWie viele " + pizza + " hätten Sie gerne? "))
            if anzahl>0:
                return anzahl
            else: 
                print("Die Zahl ist ungültig")
        except ValueError:
            print("Die Zahl ist ungültig")

    
        
summe = 0
while True:
    frage_auswahl()
    anzahl = frage_anzahl()
    kosten_temp= anzahl * preis
    summe = summe + kosten_temp


    while True:
        nachfrage=input("Darf es noch etwas sein? ").lower()
        if nachfrage=="ja":
            break
        elif nachfrage == "nein":
            break
        else:
            print("Das war keine ja/nein")

    if nachfrage == "nein":
        if summe > 30:
            summe_rabbat=round(summe * 0.9,2)
            rabbat_euro=round(summe * 0.1,2)
            print("\nDa ihre Bestellung mehr als 30€ kostete erhalten sie 10% Rabbat.")
            print(f"\nIhr Rabbat beträgt: {rabbat_euro:.2f} €")
            print(f"\nZu Zahlen sind: {summe_rabbat:.2f}€")
            print("\nVielen Dank für ihren kauf bei Hendriks Pizza")

            

        else:
            print(f"\nDas kostet dann:{summe:.2f}€")
            print("\nVielen Dank für ihren kauf bei Hendriks Pizza")
        break
            
                
    

