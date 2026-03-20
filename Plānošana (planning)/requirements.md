
# Sistēmas prasības

Šī programma ir izdevumu izsekotājs Python valodā. Sistēmas mērķis ir palīdzēt lietotājam reģistrēt savus ikdienas izdevumus, analizēt tos un eksportēt datus CSV formātā.

## Funkcionālās prasības
1. Lietotājs var pievienot jaunu izdevumu:
   - datums
   - summa
   - kategorija
   - apraksts (pēc izvēles)

2. Lietotājs var apskatīt visu izdevumu sarakstu.

3. Lietotājs var filtrēt izdevumus:
   - pēc kategorijas
   - pēc mēneša
   - pēc summas intervāla

4. Lietotājs var dzēst izdevumu pēc tā ID.

5. Programma spēj aprēķināt:
   - kopējos mēneša izdevumus
   - izdevumus pa kategorijām
   - kopsavilkumu par visu periodu

6. Datus var eksportēt uz CSV failu.

## Nefunkcionālās prasības
- Programmai jābūt darbspējīgai bez interneta.
- Dati glabājas Python objektos (list/dict) sesijas laikā.
- Kods jāsadala loģiskos moduļos (app, data/storage, logic, export).
- Jābūt skaidrai kļūdu pārbaudei (nepareiza summa, tukši lauki u.c.).

## Rezultāts
Pilnībā dokumentēta Python programma ar 100+ rindiņām koda un GitHub repo.

