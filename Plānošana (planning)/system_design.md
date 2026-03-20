
# Sistēmas arhitektūras apraksts

Projekts sastāvēs no četriem galvenajiem moduļiem:

## 1. app.py — Lietotāja interfeiss (CLI)
- Apstrādā lietotāja izvēles (pievienot, parādīt, filtrēt, dzēst)
- Parāda rezultātus terminālī
- Deleģē darbības loģikai

## 2. logic.py — Biznesa loģika
- Validē datus
- Aprēķina kopsavilkumus un filtrus
- Meklē izdevumus pēc kritērijiem
- Organize datu struktūras

## 3. storage.py — Datu slānis
- Glabā izdevumu list/dict objektus
- Izveido ID
- Veic dzēšanu un ievietošanu

## 4. export.py — Eksports
- Izveido CSV failu
- Formatē datus struktūrā, kas piemērota rakstīšanai failā

## Kopējā darbplūsma
1. Lietotājs ievada komandu.
2. `app.py` saņem izvēli un ievada datus.
3. `logic.py` tos pārbauda un nosūta uz `storage.py`.
4. Rezultāti tiek atgriezti `app.py`.
5. Lietotājs saņem kopsavilkumus vai eksportē datus.

## Kļūdu pārbaude
- Tukši lauki
- Nederīga summa
- Nepareizs datuma formāts
- Nepareiza kategorija

## Sistēmas mērķis
Vienkāršs, skaidrs izdevumu izsekotājs, ko viegli uzturēt un paplašināt.

