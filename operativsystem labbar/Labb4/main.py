# Siye Abera
# Labb 4 - Operativsystem
# Datum: 2026-12-05
# Källor: Google, YouTube och AI
from threading import Thread, Lock  # KOMMENTAR: Importerar Thread (för att skapa trådar) och Lock (för lås)
import time  # KOMMENTAR: Importerar time för att kunna pausa trådar med sleep
import datetime  # KOMMENTAR: Importerar datetime för att hämta aktuellt datum och tid

shared_text = "Hej!"  # KOMMENTAR: Den delade texten som läsare läser och skrivare ändrar
resurce_lock = Lock()  # KOMMENTAR: Lås som skyddar den delade resursen (shared_text)
read_count = 0  # KOMMENTAR: Räknar hur många läsare som är inne i kritisk sektion just nu
read_count_lock = Lock()  # Lås för att skydda read_count
write_waiting_lock = Lock()  # Lås för att skydda write_waiting_count
write_waiting = 0  # Räknare för väntande skrivtrådar

def reader(nr):                                  # <-- läsaren får ett nummer
    global read_count  # KOMMENTAR: Säger att vi använder den globala variabeln read_count
    global shared_text  # KOMMENTAR: Säger att vi använder den globala variabeln shared_text
    while True:  # KOMMENTAR: Läsaren kör i en oändlig loop
        while True:  # KOMMENTAR: Loop som väntar tills ingen skrivare väntar (skrivare har företräde)
            write_waiting_lock.acquire()  # KOMMENTAR: Låser för att säkert kunna läsa write_waiting
            if write_waiting == 0:  # KOMMENTAR: Om ingen skrivare väntar...
                write_waiting_lock.release()  # KOMMENTAR: ...släpp låset...
                break  # KOMMENTAR: ...och gå vidare till läsningen
            write_waiting_lock.release()  # KOMMENTAR: En skrivare väntar, släpp låset
            time.sleep(0.1)  # Vänta lite innan nästa försök

        read_count_lock.acquire()  # KOMMENTAR: Låser read_count så att bara en tråd ändrar den åt gången
        read_count += 1  # KOMMENTAR: Ökar antalet läsare som är inne
        antal = read_count                       # <-- spara antalet medan låset hålls
        if read_count == 1:  # KOMMENTAR: Kollar om detta är den första läsaren
            resurce_lock.acquire()  # Första läsaren låser resursen
        read_count_lock.release()  # KOMMENTAR: Släpper låset för read_count

        # Läsning
        print(f"[LÄSARE {nr}] går in i kritisk sektion (läsare inne: {antal})\n", end="")  # KOMMENTAR: Skriver ut att läsaren går in och hur många som är inne
        print(f"[LÄSARE {nr}] läser: {shared_text}\n", end="")  # KOMMENTAR: Skriver ut vad läsaren läser från den delade texten
        time.sleep(1)  # Simulera lästid INNE i kritisk sektionen

        read_count_lock.acquire()  # KOMMENTAR: Låser read_count igen innan den ändras
        read_count -= 1  # KOMMENTAR: Minskar antalet läsare eftersom denna läsare går ut
        antal = read_count  # KOMMENTAR: Sparar antalet kvarvarande läsare medan låset hålls
        if read_count == 0:  # KOMMENTAR: Kollar om detta var den sista läsaren
            resurce_lock.release()  # Sista läsaren släpper resursen
        read_count_lock.release()  # KOMMENTAR: Släpper låset för read_count
        print(f"[LÄSARE {nr}] går ut ur kritisk sektion (läsare kvar: {antal})\n", end="")  # KOMMENTAR: Skriver ut att läsaren går ut och hur många som är kvar

        time.sleep(1)  # KOMMENTAR: Väntar en sekund innan läsaren försöker läsa igen

def writer1():  # KOMMENTAR: Skrivare 1 skriver in aktuellt datum och tid i vanlig ordning
    global shared_text  # KOMMENTAR: Säger att vi använder den globala variabeln shared_text
    global write_waiting  # KOMMENTAR: Säger att vi använder den globala variabeln write_waiting
    while True:  # KOMMENTAR: Skrivaren kör i en oändlig loop
        # Stoppa nya läsare
        write_waiting_lock.acquire()  # KOMMENTAR: Låser write_waiting så att bara en tråd ändrar den
        write_waiting += 1  # KOMMENTAR: Ökar antalet väntande skrivare så att nya läsare stoppas
        write_waiting_lock.release()  # KOMMENTAR: Släpper låset för write_waiting

        # Vänta på att läsare går ut
        resurce_lock.acquire()  # KOMMENTAR: Tar resurslåset, väntar här tills alla läsare har gått ut

        print("[SKRIVARE 1] går in i kritisk sektion")  # KOMMENTAR: Skriver ut att skrivaren går in
        old_value = shared_text  # KOMMENTAR: Sparar det gamla värdet för att kunna skriva ut det
        new_value = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")  # KOMMENTAR: Hämtar datum och tid som text, t.ex. 2026-12-05 14:30:00
        shared_text = new_value  # KOMMENTAR: Skriver det nya värdet till den delade texten
        print("[SKRIVARE 1] skrev:", old_value, "->", new_value)  # KOMMENTAR: Skriver ut gammalt och nytt värde
        print("[SKRIVARE 1] lämnar kritisk sektion\n")  # KOMMENTAR: Skriver ut att skrivaren lämnar
        resurce_lock.release()  # KOMMENTAR: Släpper resurslåset så att andra kan komma in

        # Skrivaren går ut
        write_waiting_lock.acquire()  # KOMMENTAR: Låser write_waiting innan den ändras
        write_waiting -= 1  # KOMMENTAR: Minskar antalet väntande skrivare
        write_waiting_lock.release()  # KOMMENTAR: Släpper låset för write_waiting

        time.sleep(1)  # KOMMENTAR: Väntar en sekund innan skrivaren skriver igen

def writer2():  # KOMMENTAR: Skrivare 2 skriver in datum och tid baklänges
    global shared_text  # KOMMENTAR: Säger att vi använder den globala variabeln shared_text
    global write_waiting  # KOMMENTAR: Säger att vi använder den globala variabeln write_waiting

    while True:  # KOMMENTAR: Skrivaren kör i en oändlig loop
        # Stoppa nya läsare
        write_waiting_lock.acquire()  # KOMMENTAR: Låser write_waiting så att bara en tråd ändrar den
        write_waiting += 1  # KOMMENTAR: Ökar antalet väntande skrivare så att nya läsare stoppas
        write_waiting_lock.release()  # KOMMENTAR: Släpper låset för write_waiting

        # Vänta på att läsare går ut
        resurce_lock.acquire()  # KOMMENTAR: Tar resurslåset, väntar här tills alla läsare har gått ut

        print("[SKRIVARE 2] går in i kritisk sektion")  # KOMMENTAR: Skriver ut att skrivaren går in
        now = datetime.datetime.now()  # KOMMENTAR: Hämtar aktuellt datum och tid
        # datum och tid
        date = now.strftime("%Y-%m-%d")  # KOMMENTAR: Gör om datumet till text, t.ex. 2026-12-05
        time_str = now.strftime("%H:%M:%S")  # KOMMENTAR: Gör om tiden till text, t.ex. 14:30:00
        # Dela upp datum
        year, month, day = date.split("-")  # KOMMENTAR: Delar upp datumet i år, månad och dag
        reversed_date = day + ":" + month + ":" + year  # KOMMENTAR: Sätter ihop datumet baklänges (dag:månad:år)
        # Dela upp hours
        hour, minute, second = time_str.split(":")  # KOMMENTAR: Delar upp tiden i timme, minut och sekund
        reversed_time = second + ":" + minute + ":" + hour  # KOMMENTAR: Sätter ihop tiden baklänges (sekund:minut:timme)
        # Slå ihop
        new_value = reversed_date + " " + reversed_time  # KOMMENTAR: Slår ihop baklänges datum och tid till en text
        old_value = shared_text  # KOMMENTAR: Sparar det gamla värdet för att kunna skriva ut det
        shared_text = new_value  # KOMMENTAR: Skriver det nya värdet till den delade texten
        print("[SKRIVARE 2] skrev:", old_value, "->", new_value)  # KOMMENTAR: Skriver ut gammalt och nytt värde
        print("[SKRIVARE 2] lämnar kritisk sektion\n")  # KOMMENTAR: Skriver ut att skrivaren lämnar
        resurce_lock.release()  # KOMMENTAR: Släpper resurslåset så att andra kan komma in

        # Skrivaren går ut
        write_waiting_lock.acquire()  # KOMMENTAR: Låser write_waiting innan den ändras
        write_waiting -= 1  # KOMMENTAR: Minskar antalet väntande skrivare
        write_waiting_lock.release()  # KOMMENTAR: Släpper låset för write_waiting

        time.sleep(1)  # KOMMENTAR: Väntar en sekund innan skrivaren skriver igen

Thread(target=reader, args=(1,)).start()  # KOMMENTAR: Skapar och startar läsare 1 som en egen tråd
Thread(target=writer1).start()  # KOMMENTAR: Skapar och startar skrivare 1 som en egen tråd
Thread(target=reader, args=(2,)).start()  # KOMMENTAR: Skapar och startar läsare 2 som en egen tråd
Thread(target=writer2).start()  # KOMMENTAR: Skapar och startar skrivare 2 som en egen tråd
Thread(target=reader, args=(3,)).start()  # KOMMENTAR: Skapar och startar läsare 3 som en egen tråd

# Programmet löser läsare-skrivare-problemet med trådar och lås, där skrivare
# har företräde. Tre läsare läser en delad text och två skrivare uppdaterar den
# med datum och tid (skrivare 2 skriver dem baklänges).
