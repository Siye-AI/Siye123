# Operativsystem – laborationer

Laborationer i kursen Operativsystem, kandidatprogrammet i datateknik vid Mittuniversitetet.

**Författare:** Siye Abera

| Labb | Innehåll | Filer |
|------|----------|-------|
| [Labb1](Labb1/) | Kommandotolken i Windows | `Labb1.pdf` |
| [Labb2](Labb2/) | Linux-terminalen och skalskript | `Labb2.pdf`, `labb2.zip` |
| [Labb3](Labb3/) | Minnesallokering i C++ | `Minneslabb.cpp`, projektfiler, `Minneslabb_forklaringar.docx` |
| [Labb4](Labb4/) | Läsare–skrivare-problemet med trådar i Python | `main.py` |

## Labb1 – Windows

Labben går igenom grundläggande kommandon i `cmd`: `cd`, `find`, `dir`, `where`, `tree`, `ping` och `tracert`. Den visar också hur miljövariabeln `PATH` fungerar och vad som händer när den töms. Med Prestandaövervakaren mäts processortid, privilegierad tid, användartid och vilotid. Systeminformation läses av, och processer och prioriteter granskas i Aktivitetshanteraren.

## Labb2 – Linux

Labben körs i Ubuntu i VirtualBox och tar upp:

- filkommandon: `ls`, `mkdir`, `mv`, `which`, `cat` och `chmod`
- pipes och omdirigering, till exempel `sort < test.txt | uniq > sorterad-test.txt`
- systeminformation med `uname`, `free`, `vmstat`, `df` och `/proc/cpuinfo`
- processer i `top`/`htop`, prioriteter (PRI/NI) och `renice`
- att stoppa och återuppta processer med Ctrl+Z och `fg`

I `labb2.zip` finns skalskriptet `shelfsorter.sh`, som sorterar och skriver ut möbeldata från `mobler.txt` (`-p` skriver ut, `-s {i|n|v|l|b|h}` sorterar på vald kolumn och `--help` visar hjälp).

## Labb3 – Minneslabb (C++)

Programmet allokerar minne i block om 1 GiB eller 1 KiB, efter vad användaren väljer, tills `new` kastar `bad_alloc`. Då skrivs det ut hur mycket minne som hann allokeras totalt. Resultaten och förklaringarna finns i `Minneslabb_forklaringar.docx`.

Projektet byggs i Visual Studio genom att öppna `Minneslabb.slnx`.

## Labb4 – Läsare–skrivare (Python)

Programmet löser läsare–skrivare-problemet med trådar och lås, där skrivarna har företräde. Tre läsartrådar läser en delad text. Två skrivartrådar uppdaterar den med aktuellt datum och tid, och skrivare 2 skriver dem baklänges.

Kör programmet med:

```
python main.py
```
