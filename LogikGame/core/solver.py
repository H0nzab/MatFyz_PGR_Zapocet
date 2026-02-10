from itertools import permutations
from .engine import vyhodnot_pokus
import random

class LogikSolver:
    def __init__(self, pocet=5, rozsah=8):
        # Vygeneruje všechny permutace jednou při startu
        self.kandidati = list(permutations(range(1, rozsah + 1), pocet))
        self.puvodni_pocet = len(self.kandidati)

    # Hlavní část mého programu 
    # Důkaz správnosti přes matematickou indukci
    def filtruj(self, posledni_tip, vysledek):
        """Odstraní nevyhovující kombinace."""
        self.kandidati = [
            k for k in self.kandidati 
            if vyhodnot_pokus(k, posledni_tip) == vysledek
        ]

    def ziskej_odhad_pravdepodobnosti(self):
        """Vrátí pravděpodobnost na základě zbývajících možností"""
        if not self.kandidati:
            return 0
        return (1 / len(self.kandidati)) * 100

    def navrhni_tip(self):
        """Vrátí další tip (náhodný ze zbývajících)."""
        return random.choice(self.kandidati) if self.kandidati else None
    
    # Jenom návrh lepšího tipování 
    # V podstatě operuje o jednu úroveň dopředu a zjistí, jak moc tip ořeže zbylé možnosti
    # Poté zvolí tip, který ořeže nejvíce
    """
    def navrhni_nejlepsi_tip(self):
        # Implementace zjednodušeného Minimaxu pro hledání nejlepšího tahu.
        if len(self.kandidati) > 500: 
            # Vezmeme náhodný tip
            return random.choice(self.kandidati)
            
        nejlepsi_tah = None
        min_max_zbyvajicich = float('inf')

        # Prohledáváme kandidáty a hledáme ten, který nejvíc zmenší seznam
        for tip in self.kandidati[:100]: # Omezení na vzorek pro rychlost
            skore_odpovedi = {}
            for k in self.kandidati:
                res = vyhodnot_pokus(k, tip)
                skore_odpovedi[res] = skore_odpovedi.get(res, 0) + 1
            
            max_pro_tento_tip = max(skore_odpovedi.values())
            if max_pro_tento_tip < min_max_zbyvajicich:
                min_max_zbyvajicich = max_pro_tento_tip
                nejlepsi_tah = tip
                
        return nejlepsi_tah if nejlepsi_tah else self.kandidati[0]
    """