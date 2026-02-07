import tkinter as tk
from tkinter import messagebox
from .base_gui import BaseLogikGUI, BARVY
from core.engine import vyhodnot_pokus

class SoloMode(BaseLogikGUI):
    def __init__(self, root):
        from core.solver import LogikSolver
        super().__init__(root, "Logik - Hádejte sami")
        self.mozek = LogikSolver()
        self.tah = 0
        self.vytvor_rozhrani()

    def vytvor_rozhrani(self):
        self.root.geometry("500x850")
        
        # --- HORNÍ LIŠTA (Menu) ---
        top_bar = tk.Frame(self.root, bg="#ecf0f1", pady=5)
        top_bar.pack(fill=tk.X)
        
        tk.Button(top_bar, text="⬅ Zpět do menu", command=self.root.destroy, 
                  bg="#95a5a6", fg="white", font=("Arial", 9)).pack(side=tk.LEFT, padx=10)
        
        tk.Label(self.root, text="HÁDEJTE KOMBINACI", font=("Arial", 16, "bold"), pady=10).pack()
        
        # --- 1. VOLBA BAREV (Tlačítka 1-8) ---
        self.controls_wrapper = tk.Frame(self.root) # Obal pro snadné skrytí na konci
        self.controls_wrapper.pack()

        color_frame = tk.Frame(self.controls_wrapper, pady=10)
        color_frame.pack()
        
        for i in range(1, 9):
            btn = tk.Button(
                color_frame, bg=BARVY[i], width=4, height=2,
                command=lambda n=i: self.pridej_barvu(n)
            )
            btn.grid(row=0, column=i-1, padx=2)

        # --- 2. AKTUÁLNÍ VÝBĚR ---
        self.canvas_current = tk.Canvas(self.controls_wrapper, width=300, height=60, bg="white", highlightthickness=1)
        self.canvas_current.pack(pady=10)
        
        btn_box = tk.Frame(self.controls_wrapper)
        btn_box.pack()
        
        self.check_btn = tk.Button(btn_box, text="Odeslat pokus", state=tk.DISABLED, 
                                   command=self.zkontroluj, width=15, bg="#27ae60", fg="white")
        self.check_btn.pack(side=tk.LEFT, padx=5)
        
        tk.Button(btn_box, text="Smazat", command=self.smaz_vyber, width=10).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_box, text="AI Nápověda", command=self.ai_tah, fg="#2980b9").pack(side=tk.LEFT, padx=5)

        # --- 3. HISTORIE ---
        tk.Label(self.root, text="Historie pokusů:", font=("Arial", 10, "italic")).pack(pady=(20, 0))
        self.canvas_history = tk.Canvas(self.root, bg="#f8f8f8", highlightthickness=0)
        self.canvas_history.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)

    def pridej_barvu(self, n):
        if n not in self.aktualni_tip and len(self.aktualni_tip) < 5:
            self.aktualni_tip.append(n)
            self.prekresli_vyber()
        
        if len(self.aktualni_tip) == 5:
            self.check_btn.config(state=tk.NORMAL)

    def smaz_vyber(self):
        self.aktualni_tip = []
        self.canvas_current.delete("all")
        self.check_btn.config(state=tk.DISABLED)

    def prekresli_vyber(self):
        self.canvas_current.delete("all")
        for i, cislo in enumerate(self.aktualni_tip):
            x = 35 + (i * 55)
            self.nakresli_kulicku(self.canvas_current, x, 30, cislo)

    def zkontroluj(self):
        self.tah += 1
        c, b = vyhodnot_pokus(self.tajny_kod, self.aktualni_tip)
        
        # Aktualizace solveru pro nápovědu
        self.mozek.filtruj(tuple(self.aktualni_tip), (c, b))
        
        self.vykresli_historii(self.aktualni_tip, c, b)
        
        if c == 5:
            self.zobraz_konec_hry()
        else:
            self.smaz_vyber()

    def vykresli_historii(self, tip, c, b):
        y = 25 + (self.tah - 1) * 45
        self.canvas_history.create_text(25, y, text=f"{self.tah}.", font=("Arial", 10))
        for i, cislo in enumerate(tip):
            x = 70 + (i * 35)
            self.nakresli_kulicku(self.canvas_history, x, y, cislo, r=12)
        res_text = f"● {c}   ○ {b}"
        self.canvas_history.create_text(280, y, text=res_text, font=("Arial", 11, "bold"), anchor="w")

    def ai_tah(self):
        tip = self.mozek.navrhni_tip()
        if tip:
            messagebox.showinfo("AI radí", f"Zkus tuto kombinaci: {tip}")

    def zobraz_konec_hry(self):
        """Skryje ovládání a zobrazí tlačítka pro restart nebo menu."""
        self.controls_wrapper.pack_forget()
        
        end_frame = tk.Frame(self.root, pady=20)
        end_frame.pack()
        
        tk.Label(end_frame, text=f"VÍTĚZSTVÍ! Uhodnuto v {self.tah}. tahu.", 
                 font=("Arial", 12, "bold"), fg="#27ae60").pack(pady=10)
        
        btn_box = tk.Frame(end_frame)
        btn_box.pack()
        
        tk.Button(btn_box, text="Hrát znovu", command=self.restart_hry, 
                  bg="#3498db", fg="white", width=15, height=2).pack(side=tk.LEFT, padx=10)
        
        tk.Button(btn_box, text="Hlavní menu", command=self.root.destroy, 
                  bg="#95a5a6", fg="white", width=15, height=2).pack(side=tk.LEFT, padx=10)

    def restart_hry(self):
        parent = self.root.master
        self.root.destroy()
        from ui.solo_mode import SoloMode
        SoloMode(tk.Toplevel(parent))