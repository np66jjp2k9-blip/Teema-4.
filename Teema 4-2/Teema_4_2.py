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
        if vastus.lower() in ["jah", "ja"]:
            while True:
                kogus=input(f"Kui palju {ost} soovite osta? ")
                if kogus.isdigit():
                    kogus=int(kogus)
                    hind=hinnad[ostud.index(ost)]
                    summa=round(kogus*hind, 2)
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
    print(f"{toode}: {kogus} x {hind:.2f}£ = {summa:.2f}£")
    kokku+=summa
print("-------------------------")
print(f"Kokku: {kokku:.2f}£")


#2 hinded

hinded = [4, 5, 3, 4, 5, 2, 5, 4, 5]

print("Hinnete arv:", len(hinded))
print("Keskmine hinne:", round(sum(hinded) / len(hinded), 2))
print("Parim hinne:", max(hinded))
print("Halvim hinne:", min(hinded))
print("Viite:", hinded.count(5))

#3 Nädalapäev

päevad=["Esmaspäev",
        "Teisipäev",
        "Kolmapäev",
        "Neljapäev",
        "Reede",
        "Laupäev",
        "Pühapäev"]
while True:
    try:
        number=int(input("Sisesta number 1-7: "))
        if 1 <= number <=7:
            print(f"{number}. Päev on {päevad[number-1]}")
            break
        else:
            print("Palun sisesta number vahemikus 1-7.")
    except ValueError:
        print("Palun sisesta korrektne number.")

#4 Viis arvu 

arvud = []
for i in range(5):
    arv = int(input(f"Sisesta {i+1}. arv: "))
    arvud.append(arv)
print("Sisestatud arvud:", arvud)
print("Arvud tagurpidi:", arvud[::-1])
print("Arvud kasvavalt:", sorted(arvud))

#5 Paaris ja paaritu 

import random

arvud = []
paaris = []
paaritud = []

for i in range(10):
    arvud.append(random.randint(1, 100))

for arv in arvud:
    if arv % 2 == 0:
        paaris.append(arv)
    else:
        paaritud.append(arv)

print("Juhuslikud arvud:", arvud)
print("Paarisarvud:", paaris, "Kokku:", len(paaris))
print("Paaritud arvud:", paaritud, "Kokku:", len(paaritud))

#6. Pikim sõna
lause = input("Sisesta lause: ")
sõnad = lause.split()

print("Sõnade arv:", len(sõnad))
print("Pikim sõna:", max(sõnad, key=len))
print("Sõnad tähestiku järjekorras:", sorted(sõnad))

#7. Kordused välja
arvud = [3, 1, 3, 7, 1, 9, 7, 3]
uued = []

for arv in arvud:
    if arv not in uued:
        uued.append(arv)

print("Algne list:", arvud)
print("Kordusteta list:", uued)

#8. Loto

import random

loto = random.sample(range(1, 51), 6)
arvud = []
tabamused = []

for i in range(6):
    arv = int(input(f"Sisesta {i+1}. arv: "))
    arvud.append(arv)

for arv in arvud:
    if arv in loto and arv not in tabamused:
        tabamused.append(arv)

print("Loositud arvud:", sorted(loto))
print("Sinu arvud:", sorted(arvud))
print("Tabamused:", tabamused)
print("Tabamuste arv:", len(tabamused))

#9. Korrutustabel listis

tabel=[]

for i in range(1, 6):
    rida = []
    for j in range(1,6):
        rida.append(i * j)
    tabel.append(rida)

for rida in tabel:
    for arv in rida:
        print(f"{arv:4}", end="")
    print()
