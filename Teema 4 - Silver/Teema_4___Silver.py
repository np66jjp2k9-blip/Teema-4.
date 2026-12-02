# coding: cp1257

#1. Ostunimekiri
from random import*
ostud=["piim", "sai", "leib", "juust", "vorst"]
hinnad=[]
arve=[]
for i in range(len(ostud)):
    hind=round(uniform(0.5, 3), 2)
    hinnad.append(hind)
print("Tere tulemast poodi")
print("Meil on järgmised tooted:", ostud)
print("Hinnad on järgmised:", hinnad)
for i in range(len(ostud)):
    print(f"{ostud[i]} - {hinnad[i]}£")

for ost in ostud:
    while True:
        vastus=input(f"Kas soovite osta {ost}? (jah/ei): ")
        if vastus.lower()=="jah":
            while True:
                kogus=input(f"Kui palju {ost} soovite osta? ")
                if kogus.isdigit():
                    kogus=int(kogus)
                    hind=hinnad[ostud.index(ost)]
                    summa=kogus*hind
                    arve.append((ost, kogus, hind, summa))
                    break
                else:
                    print("Sisestatud kogus ei ole korrektne.")
            break
        elif vastus.lower()=="ei":
            break
        else:
            print("Palun vastake 'jah' või 'ei'.")

print("\nTsekk:")
kokku=0
for toode, kogus, hind, summa in arve:
    print(f"{toode}: {kogus} x {hind}´£ = {summa}£")
    kokku+=summa
print("-------------------------")
print(f"Kokku: {kokku}£")