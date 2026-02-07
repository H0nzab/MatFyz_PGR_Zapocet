import random
from itertools import permutations
import time

def vyhodnot_pokus(tajny_kod, tip):
    """Logické jádro: Porovná tip s tajným kódem."""
    cerny = sum(1 for i in range(len(tip)) if tip[i] == tajny_kod[i])
    bily = sum(1 for x in tip if x in tajny_kod) - cerny
    return cerny, bily

def automaticky_resitel():
    # 1. Uživatel zadá tajný kód, který bude PC hádat
    print("--- NASTAVENÍ HRY ---")
    while True:
        try:
            vstup = input("Zadej tajnou kombinaci 5 unikátních čísel (1-8) oddělených mezerou: ")
            tajny_kod = tuple(int(x) for x in vstup.split())
            if len(tajny_kod) == 5 and len(set(tajny_kod)) == 5 and all(1 <= x <= 8 for x in tajny_kod):
                break
            print("Neplatný kód! Musí to být 5 unikátních čísel od 1 do 8.")
        except ValueError:
            print("Zadávej pouze čísla.")

    # 2. Příprava řešitele
    vsechny_moznosti = list(permutations(range(1, 9), 5))
    kandidati = vsechny_moznosti.copy()
    
    print(f"\nSpouštím simulaci pro kód: {tajny_kod}")
    print(f"Výchozí počet kombinací: {len(kandidati)}")
    print("-" * 30)

    pokus = 0
    while True:
        pokus += 1
        input("\n[Stiskni ENTER pro další tah počítače...]")
        
        # Strategie: Počítač vybere náhodného kandidáta ze zbývajících
        tip = random.choice(kandidati)
        
        # Automatické vyhodnocení funkcí (místo uživatele)
        c, b = vyhodnot_pokus(tajny_kod, tip)
        
        sance = (1 / len(kandidati)) * 100
        
        print(f"POKUS č. {pokus}: {tip}")
        print(f"Hodnocení: Černé: {c}, Bílé: {b}")
        print(f"Pravděpodobnost správného odhadu byla: {sance:.2f} %")

        if c == 5:
            print(f"\nHOTOVO! Počítač odhalil kód '{tip}' během {pokus} pokusů.")
            break

        # 3. Filtrace - zúžení seznamu pro příští kolo
        pred_filtrem = len(kandidati)
        kandidati = [k for k in kandidati if vyhodnot_pokus(k, tip) == (c, b)]
        
        print(f"Z analýzy vyřazeno {pred_filtrem - len(kandidati)} kombinací, zbývá {len(kandidati)} možností.")

if __name__ == "__main__":
    automaticky_resitel()