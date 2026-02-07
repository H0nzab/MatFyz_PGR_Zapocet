from itertools import permutations
from .engine import vyhodnot_pokus

class LogikSolver:
    def __init__(self, pocet=5, rozsah=8):
        # Vygeneruje všechny permutace jednou při startu
        self.kandidati = list(permutations(range(1, rozsah + 1), pocet))
        self.puvodni_pocet = len(self.kandidati)

    def filtruj(self, posledni_tip, vysledek):
        """Odstraní nevyhovující kombinace."""
        self.kandidati = [
            k for k in self.kandidati 
            if vyhodnot_pokus(k, posledni_tip) == vysledek
        ]

    def ziskej_odhad_pravdepodobnosti(self):
        if not self.kandidati:
            return 0
        return (1 / len(self.kandidati)) * 100

    def navrhni_tip(self):
        """Vrátí další tip (náhodný ze zbývajících)."""
        import random
        return random.choice(self.kandidati) if self.kandidati else None
    
    def navrhni_nejlepsi_tip(self):
        """Implementace zjednodušeného Minimaxu pro hledání nejlepšího tahu."""
        if len(self.kandidati) > 500: 
            # Pokud je možností moc, minimax by trval věčnost, vezmeme náhodný
            import random
            return random.choice(self.kandidati)
            
        nejlepsi_tah = None
        min_max_zbyvajicich = float('inf')

        # Prohledáváme kandidáty a hledáme ten, který nejvíc 'řeže' seznam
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