class Pilota:
    def __init__(self, nev, csapat, nemzet, rajtszam, osszpont):
        self.nev = nev
        self.csapat = csapat
        self.nemzet = nemzet
        self.rajtszam = rajtszam
        self.osszpont = osszpont

pilotak = []
with open('pilotak.txt', 'r', encoding='utf-8') as forrasfajl:
    for sor in forrasfajl:
        adatok = sor.strip().split(';')
        pilota= Pilota(adatok[0], adatok[1], adatok[2], int(adatok[3]), int(adatok[4]))
        pilotak.append(pilota)

print(f"3.2. feladat: Az állományban {len(pilotak)} pilóta adatai szerepelnek.")

legtobb_pont = pilotak[0]
for pilota in pilotak:
    if pilota.osszpont > legtobb_pont.osszpont:
        legtobb_pont == pilota

print(f"3.3. feladat: A legtöbb pontot szerző pilóta:\nNév: {legtobb_pont.nev}\nCsapat:{legtobb_pont.csapat}\nNemzetiség:{legtobb_pont.nemzet}\nRajtszám:{legtobb_pont.rajtszam}\nPontszám:{legtobb_pont.osszpont}")

kert_csapat = input("3.4. feladat: Írjon be egy csapatnevet: ")
print(f"A {kert_csapat} pilótái:")
for pilota in pilotak:
    if pilota.csapat == kert_csapat:
        print(pilota.nev)

spanyol_pont = 0
spanyol_pilotak = 0
for pilota in pilotak:
    if pilota.nemzet == "spanyol":
        spanyol_pilotak += 1
        spanyol_pont += pilota.osszpont
spanyol_atlag = spanyol_pont / spanyol_pilotak


print(f"3.5. feladat: A spanyol pilóták átlagos pontszáma {spanyol_atlag:.2f} pont.")