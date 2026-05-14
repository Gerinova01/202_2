"""
2. feladat: Köridő szimuláció (14 pont) - Közepes
Írjon programot motogp_koridok.py néven.

A programban hozzon létre egy függvényt gyors_kor néven, ami egy egész számot (köridőt másodpercben) kap paraméterként, és igaz értéket ad vissza, ha a köridő 105-nél kisebb (szigorúan kisebb, azaz < 105), egyébként hamis értékkel térjen vissza.

Ezután generáljon 120 db 95 és 120 közé eső véletlen egész számot (szimulált köridők másodpercben), és a függvény felhasználásával számolja meg, hogy hány köridő volt 105 másodpercnél gyorsabb. Állapítsa meg, hogy ez az összes kör hány százaléka! Az eredményt a minta szerint írja ki; a százalékot 2 tizedes pontossággal!

Minta (a számok a véletlentől függőek lesznek, a forma legyen ilyen):
A 120 körből 52 volt 105 másodpercnél gyorsabb.
Ez az összes kör 43.33%-a.
"""

def gyors_kor(korido):
    if korido < 105:
        return True
    else:
        return False

import random

gyors_korok = 0
for i in range(120):
    kor = random.randint(95, 120)
    if gyors_kor(kor):
        gyors_korok += 1

szazalek = (gyors_korok / 120) * 100

print(f"A 120 körből {gyors_korok} volt 105 másodpercnél gyorsabb.")
print(f"Ez az összes kör {szazalek:.2f}%-a.")
