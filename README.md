# Security Integrity Monitor 1.0

Ett Pythonprojekt som kontrollerar om en simulerad
konfigurationsfil har ändrats.

## Syfte

Programmet läser filens bytes och beräknar ett SHA-256-hashvärde.
Värdet kan sparas som en baseline och jämföras med filens
hashvärde vid en senare kontroll.

Filintegritet innebär här att kontrollera om filens byteinnehåll
är oförändrat jämfört med den sparade referensen.

## Projektets filer

- main.py: Visar menyn och skriver ut resultatet.
- integrity.py: Innehåller funktionerna för hashberäkning,
  skapande av baseline och jämförelse.
- test_files/system_config.txt: Innehåller simulerade inställningar.
- baseline.json: Lagrar filens referensvärde.
- README.md: Beskriver projektet och testerna.
- .gitignore: Anger vilka filer Git ska ignorera.

## Krav

Python 3 behövs. Programmet använder bara standardbiblioteket:

- pathlib
- hashlib
- json

## Starta programmet

Öppna terminalen i projektmappen och kör:

python main.py

## Skapa en baseline

Kontrollera först att system_config.txt har rätt innehåll.

Välj 1 i menyn och skriv CREATE för att spara referensvärdet
i baseline.json.

Hashvärdet beräknas av Python. Det skrivs inte in manuellt.

Om en baseline redan finns ersätts den när detta alternativ
bekräftas. Därför ska alternativet bara användas när ett nytt
referensvärde ska sparas avsiktligt.

## Kontrollera filen

Välj 2 i menyn.

Programmet läser referensvärdet och beräknar filens aktuella
SHA-256-hash. Sedan jämförs värdena.

Baseline ändras inte vid kontrollen.

## Resultat

- MATCH: Filens hashvärde matchar referensvärdet.
- CHANGED: Filens hashvärde skiljer sig från referensvärdet.
- FILE_MISSING: Testfilen saknas.
- BASELINE_MISSING: Baseline-filen eller referensvärdet
  för testfilen saknas.

## Testning

Jag körde programmet och jämförde resultaten med det
förväntade resultatet.

| Test | Förväntat resultat | Faktiskt resultat |
| --- | --- | --- |
| Oförändrad fil | MATCH | MATCH |
| logging ändras från enabled till disabled | CHANGED | CHANGED |
| logging återställs till enabled | MATCH | MATCH |
| Testfilen byter namn tillfälligt | FILE_MISSING | FILE_MISSING |
| Baseline-filen byter namn tillfälligt | BASELINE_MISSING | Ej bekräftat |

Efter testerna ska filnamnen och testfilens ursprungliga
innehåll återställas.

## AI-granskning och förbättringsförslag

Vid AI-granskningen föreslogs att programmet även ska hantera
felaktig JSON i baseline.json med resultatet BASELINE_INVALID.

Genomförandet och testresultatet för den förbättringen är
ännu inte bekräftade i denna dokumentation.

## Begränsningar

CHANGED visar att filens innehåll skiljer sig från referensen.
Det betyder inte automatiskt att ett intrång har skett.
Även en tillåten ändring, en extra rad eller ett mellanslag
kan ändra hashvärdet.

En baseline måste skapas från en fil med känt och korrekt
innehåll. Referensvärdet behöver också skyddas mot
obehöriga ändringar.

MATCH visar att innehållet matchar referensen. Det garanterar
inte att filen är säker om referensen från början var felaktig.

Programmet visar inte vem som ändrade filen eller varför.
En tillfällig ändring som återställs före kontrollen upptäcks inte.

Hela filen läses in i minnet. Alla typer av fel hanteras inte,
till exempel behörighetsfel eller skrivfel.

Projektet använder endast simulerade inställningar.

## Versionshantering

Git används för att spara projektets utveckling och följa
ändringar.

En första commit skapades när projektfilerna var på plats:

Initialize integrity monitoring project

## AI-användning

Jag använde ChatGPT för att planera lösningen, få hjälp
att skriva koden och få förklaringar till de olika delarna.

AI hjälpte mig också att felsöka ett importfel och granska
programmet. Jag körde testerna själv och jämförde resultaten
med det som skulle hända.