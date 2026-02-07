import random

def vygeneruj_nahodny_kod(pocet=5, rozsah=8):
    """Vytvoří unikátní tajný kód."""
    return tuple(random.sample(range(1, rozsah + 1), pocet))

def vyhodnot_pokus(tajny_kod, tip):
    """Vrátí (černé, bílé) kolíčky."""
    cerny = sum(1 for i in range(len(tip)) if tip[i] == tajny_kod[i])
    bily = sum(1 for x in tip if x in tajny_kod) - cerny
    return cerny, bily

