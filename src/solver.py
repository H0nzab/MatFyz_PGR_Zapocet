from itertools import permutations
from core import vyhodnot_pokus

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