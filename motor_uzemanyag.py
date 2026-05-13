"""
1. feladat: Motor üzemanyag (8 pont) - Könnyű
Írjon programot motor_uzemanyag.py néven, ami segít kiszámolni egy MotoGP versenymotor versenyre várható üzemanyag-szükségletét!
A program kérje be a billentyűzetről:
- a versenyen teljesítendő körök számát,
- az egy körre eső átlagos fogyasztást literben,
- a motor üzemanyag-tartályának méretét literben.

Minta:
Körök száma: 25
Átlagos fogyasztás körönként (liter): 0.42
A tartály mérete (liter): 12
A versenyhez szükséges üzemanyag: 10.5 liter.
A tartály elegendő a versenyhez!

Körök száma: 30
Átlagos fogyasztás körönként (liter): 0.5
A tartály mérete (liter): 12
A versenyhez szükséges üzemanyag: 15.0 liter.
A tartály NEM elegendő! Még 3.0 liter üzemanyag szükséges.
"""

korok_szama = int(input("Körök száma: "))
fogyaszt = float(input("Átlagos fogyasztás körönként (liter): "))
tartaly = int(input("A tartály mérete (liter): "))
szukseges = korok_szama * fogyaszt
print(f"A versenyhez szükséges üzemanyag: {szukseges :.2f} liter.")
kell_meg = szukseges - tartaly

if szukseges < tartaly or szukseges == tartaly:
    print("A tartály elegendő a versenyhez!")
else:
    print(f"A tartály NEM elegendő! Még {kell_meg} liter üzemanyag szükséges.")