import tkinter as tk
from tkinter import messagebox
from core import vyhodnot_pokus, vygeneruj_nahodny_kod
from solver import LogikSolver

# Definice barev pro lepší přehlednost
BARVY = {
    1: "#FF0000", # Červená
    2: "#00FF00", # Zelená
    3: "#0000FF", # Modrá
    4: "#FFFF00", # Žlutá
    5: "#FF00FF", # Fialová
    6: "#00FFFF", # Azurová
    7: "#FFA500", # Oranžová
    8: "#8B4513"  # Hnědá
}

class LogikGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Logik (Mastermind) - 5 z 8")
        self.root.geometry("500x700") # Zvětšili jsme okno
        self.root.configure(bg="#f0f0f0")
        
        self.tajny_kod = vygeneruj_nahodny_kod()
        # DEBUG: Vypíše kód do terminálu, abys mohl testovat logiku
        print(f"DEBUG: Tajný kód pro testování: {self.tajny_kod}")
        self.mozek = LogikSolver()

        self.aktualni_tip = []
        self.vytvor_rozhrani()

    def vytvor_rozhrani(self):
        tk.Label(self.root, text="LOGIK: Najdi 5 barev", font=("Arial", 18, "bold"), bg="#f0f0f0").pack(pady=10)

        # Horní panel pro výběr barev
        btn_frame = tk.Frame(self.root, bg="#f0f0f0")
        btn_frame.pack(pady=10)

        for i in range(1, 9):
            btn = tk.Button(btn_frame, bg=BARVY[i], width=4, height=2, 
                            relief="raised", command=lambda n=i: self.pridej_cislo(n))
            btn.grid(row=0, column=i-1, padx=3)

        # Zobrazení aktuálního výběru (kolečka)
        self.canvas_tip = tk.Canvas(self.root, width=300, height=60, bg="#ffffff", highlightthickness=1)
        self.canvas_tip.pack(pady=10)
        self.kolecka_tipu = [] # Sem si uložíme ID objektů na canvasu

        # Tlačítka pod výběrem
        ctrl_frame = tk.Frame(self.root, bg="#f0f0f0")
        ctrl_frame.pack(pady=5)

        self.check_btn = tk.Button(ctrl_frame, text="Odeslat pokus", state=tk.DISABLED, 
                                   command=self.zkontroluj, font=("Arial", 10, "bold"))
        self.check_btn.grid(row=0, column=0, padx=5)

        tk.Button(ctrl_frame, text="Smazat", command=self.smaz_posledni).grid(row=0, column=1, padx=5)

        # Historie pokusů (scrollovací seznam)
        tk.Label(self.root, text="Historie tahů:", font=("Arial", 10), bg="#f0f0f0").pack()
        self.historie_frame = tk.Frame(self.root, bg="#ffffff", bd=2, relief="sunken")
        self.historie_frame.pack(padx=20, pady=10, fill=tk.BOTH, expand=True)


        self.ai_btn = tk.Button(self.root, text="Nápověda od AI", bg="#e1e1e1",
                                command=self.ai_tah, font=("Arial", 10, "italic"))
        self.ai_btn.pack(pady=5)
        
        # Štítek pro pravděpodobnost
        self.prob_label = tk.Label(self.root, text="Šance na výhru: 0.01 %", bg="#f0f0f0")
        self.prob_label.pack()

    def ai_tah(self):
        # Solver navrhne tip ze zbývajících možností
        tip = self.mozek.navrhni_tip()
        if tip:
            self.aktualni_tip = list(tip)
            self.prekresli_vyber()
            self.check_btn.config(state=tk.NORMAL)
            messagebox.showinfo("AI radí", f"Počítač doporučuje zkusit tuto kombinaci. "
                                           f"Vychází z {len(self.mozek.kandidati)} zbývajících možností.")
            
    def prekresli_vyber(self):
        self.canvas_tip.delete("all")
        for i, cislo in enumerate(self.aktualni_tip):
            x = 30 + (i * 55)
            self.canvas_tip.create_oval(x, 10, x+40, 50, fill=BARVY[cislo], outline="black")

    def pridej_cislo(self, n):
        if n not in self.aktualni_tip and len(self.aktualni_tip) < 5:
            self.aktualni_tip.append(n)
            self.prekresli_vyber()
        
        self.check_btn.config(state=tk.NORMAL if len(self.aktualni_tip) == 5 else tk.DISABLED)

    def smaz_posledni(self):
        if self.aktualni_tip:
            self.aktualni_tip.pop()
            self.prekresli_vyber()
            self.check_btn.config(state=tk.DISABLED)

    def zkontroluj(self):
        c, b = vyhodnot_pokus(self.tajny_kod, self.aktualni_tip)
        
        self.mozek.filtruj(tuple(self.aktualni_tip), (c, b))
        
        # Aktualizace pravděpodobnosti v UI
        sance = self.mozek.ziskej_odhad_pravdepodobnosti()
        self.prob_label.config(text=f"Šance na výhru: {sance:.2f} % (Možností: {len(self.mozek.kandidati)})")
        
        # Vytvoření řádku v historii
        radek = tk.Frame(self.historie_frame, bg="white")
        radek.pack(fill=tk.X, padx=5, pady=2)

        # Zobrazení barev tipu v historii
        for cislo in self.aktualni_tip:
            canvas = tk.Canvas(radek, width=25, height=25, bg="white", highlightthickness=0)
            canvas.pack(side=tk.LEFT)
            canvas.create_oval(5, 5, 20, 20, fill=BARVY[cislo])

        # Zobrazení výsledku (černé a bílé)
        vysledek_label = tk.Label(radek, text=f"  ● {c}  ○ {b}", font=("Arial", 10, "bold"), bg="white")
        vysledek_label.pack(side=tk.LEFT)

        if c == 5:
            messagebox.showinfo("GRATULACE!", "Našel jsi správnou kombinaci!")
            self.root.destroy()
        
        self.aktualni_tip = []
        self.prekresli_vyber()
        self.check_btn.config(state=tk.DISABLED)