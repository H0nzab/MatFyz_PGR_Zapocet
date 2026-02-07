import tkinter as tk
from tkinter import messagebox
from .base_gui import BaseLogikGUI, BARVY
from core.engine import vyhodnot_pokus

class ExpertMode(BaseLogikGUI):
    def __init__(self, root):
        # Import solveru uvnitř, abychom se vyhnuli cyklickým importům
        from core.solver import LogikSolver
        super().__init__(root, "Logik - Expert řešení")
        
        # Inicializace solveru - řeší chybu AttributeError z tvého screenu
        self.mozek = LogikSolver()
        self.tah = 0
        self.vytvor_rozhrani()

    def vytvor_rozhrani(self):
        self.root.geometry("600x850")
        
        # 1. HLAVIČKA s informacemi a tajným kódem
        header_frame = tk.Frame(self.root, bg="#2c3e50", pady=15)
        header_frame.pack(fill=tk.X)
        
        # Počítadlo možností vlevo
        self.status_label = tk.Label(
            header_frame, 
            text=f"Zbývá možností: {len(self.mozek.kandidati)}", 
            fg="#ecf0f1", bg="#2c3e50", font=("Arial", 11, "bold")
        )
        self.status_label.pack(side=tk.LEFT, padx=20)

        # Rámec pro zobrazení hledaného kódu vpravo nahoře
        secret_frame = tk.Frame(header_frame, bg="#34495e", padx=10, pady=5)
        secret_frame.pack(side=tk.RIGHT, padx=20)
        
        tk.Label(secret_frame, text="Hledaný kód:", fg="#bdc3c7", bg="#34495e", font=("Arial", 9)).pack()
        
        # Canvas pro malé kuličky tajného kódu (vizuální tahák pro uživatele)
        self.cvs_secret = tk.Canvas(secret_frame, width=150, height=30, bg="#34495e", highlightthickness=0)
        self.cvs_secret.pack()
        for i, cislo in enumerate(self.tajny_kod):
            x = 20 + (i * 28)
            self.nakresli_kulicku(self.cvs_secret, x, 15, cislo, r=10)

        # 2. HLAVNÍ PLOCHA (Historie tahů)
        self.canvas = tk.Canvas(self.root, bg="white", highlightthickness=0)
        self.canvas.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)

        # 3. OVLÁDACÍ PANEL (Spodní část)
        self.control_frame = tk.Frame(self.root, pady=10)
        self.control_frame.pack(fill=tk.X)

        self.step_btn = tk.Button(
            self.control_frame, 
            text="PROVÉST DALŠÍ TAH (MINIMAX)", 
            command=self.proved_tah,
            font=("Arial", 10, "bold"),
            bg="#27ae60", fg="white", height=2
        )
        self.step_btn.pack(fill=tk.X, padx=40)

    def proved_tah(self):
        self.tah += 1
        # Využití tvého optimalizovaného algoritmu ze solver.py
        tip = self.mozek.navrhni_nejlepsi_tip()
        
        if not tip:
            messagebox.showwarning("Konec", "Žádné další možnosti neexistují.")
            return

        # Vyhodnocení pokusu pomocí enginu
        c, b = vyhodnot_pokus(self.tajny_kod, tip)
        
        # Filtrace možností - klíč k "inteligenci" počítače
        self.mozek.filtruj(tip, (c, b))
        
        # Vykreslení výsledku do historie
        self.vykresli_radek(tip, c, b)
        
        # Aktualizace počtu zbývajících kombinací
        self.status_label.config(text=f"Zbývá možností: {len(self.mozek.kandidati)}")
        
        if c == 5:
            self.zobraz_konecne_volby()

    def vykresli_radek(self, tip, c, b):
        y = 30 + (self.tah - 1) * 45
        # Číslo tahu
        self.canvas.create_text(30, y, text=f"{self.tah}.", font=("Arial", 10, "bold"))
        
        # Kuličky tipu počítače
        for i, cislo in enumerate(tip):
            x = 80 + (i * 40)
            self.nakresli_kulicku(self.canvas, x, y, cislo, r=15)
            
        # Zobrazení výsledku (černé ● a bílé ○ kolíčky)
        res_text = f"● {c}   ○ {b}"
        self.canvas.create_text(320, y, text=res_text, font=("Courier", 12, "bold"), anchor="w")

    def zobraz_konecne_volby(self):
        """Nahradí tlačítko pro tah volbami pro restart nebo návrat do menu."""
        self.step_btn.pack_forget()
        
        end_frame = tk.Frame(self.control_frame)
        end_frame.pack(pady=5)
        
        tk.Label(end_frame, text="Kód nalezen!", font=("Arial", 12, "bold"), fg="#27ae60").pack()

        btn_box = tk.Frame(end_frame)
        btn_box.pack(pady=5)

        tk.Button(
            btn_box, text="Opakovat", 
            command=self.restart_hry, 
            bg="#3498db", fg="white", width=12
        ).pack(side=tk.LEFT, padx=10)

        tk.Button(
            btn_box, text="Hlavní menu", 
            command=self.root.destroy, 
            bg="#95a5a6", fg="white", width=12
        ).pack(side=tk.LEFT, padx=10)

    def restart_hry(self):
        """Zavře aktuální okno a otevře novou instanci Expert řešení."""
        parent = self.root.master # Získáme hlavní okno (root)
        self.root.destroy()
        # Znovu otevřeme toto okno z hlavního menu
        from ui.expert_mode import ExpertMode
        ExpertMode(tk.Toplevel(parent))