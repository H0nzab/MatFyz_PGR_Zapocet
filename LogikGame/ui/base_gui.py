import tkinter as tk
from core.engine import vyhodnot_pokus, vygeneruj_nahodny_kod

BARVY = {1: "#FF0000", 2: "#00FF00", 3: "#0000FF", 4: "#FFFF00", 
         5: "#FF00FF", 6: "#00FFFF", 7: "#FFA500", 8: "#8B4513"}

class BaseLogikGUI:
    def __init__(self, root, titulek="Logik"):
        self.root = root
        self.root.title(titulek)
        self.root.configure(bg="#f0f0f0")
        self.tajny_kod = vygeneruj_nahodny_kod()
        self.aktualni_tip = []
        
    def nakresli_kulicku(self, canvas, x, y, cislo, r=12):
        """Pomocná funkce pro kreslení barevných koleček."""
        return canvas.create_oval(x-r, y-r, x+r, y+r, fill=BARVY[cislo], outline="black")