import tkinter as tk
from tkinter import messagebox
from .base_gui import BaseLogikGUI, BARVY
from core.engine import vyhodnot_pokus

class DuelMode(BaseLogikGUI):
    def __init__(self, root):
        from core.solver import LogikSolver
        super().__init__(root, "Logik - DUEL (Ty vs PC)")
        self.mozek = LogikSolver()
        self.tah = 0
        self.vytvor_rozhrani()

    def vytvor_rozhrani(self):
        self.root.geometry("900x850")
        
        # Horní lišta s menu
        top_bar = tk.Frame(self.root, bg="#ecf0f1", pady=5)
        top_bar.pack(fill=tk.X)
        tk.Button(top_bar, text="⬅ Zpět do menu", command=self.root.destroy, 
                  bg="#95a5a6", fg="white").pack(side=tk.LEFT, padx=10)

        # Hlavní kontejner pro dva sloupce
        self.main_container = tk.Frame(self.root)
        self.main_container.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # --- LEVÝ PANEL (Hráč) ---
        self.left_pnl = tk.LabelFrame(self.main_container, text=" TVŮJ POSTUP ", font=("Arial", 12, "bold"))
        self.left_pnl.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)

        self.canvas_hrac = tk.Canvas(self.left_pnl, bg="white", highlightthickness=0)
        self.canvas_hrac.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        # --- PRAVÝ PANEL (Počítač) ---
        self.right_pnl = tk.LabelFrame(self.main_container, text=" POSTUP POČÍTAČE ", font=("Arial", 12, "bold"))
        self.right_pnl.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)

        self.canvas_pc = tk.Canvas(self.right_pnl, bg="#fdfdfd", highlightthickness=0)
        self.canvas_pc.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        # --- OVLÁDACÍ PANEL (Dole) ---
        self.controls_wrapper = tk.Frame(self.root, pady=10, relief=tk.RAISED, borderwidth=1)
        self.controls_wrapper.pack(fill=tk.X)

        # Výběr barev
        color_frame = tk.Frame(self.controls_wrapper)
        color_frame.pack()
        for i in range(1, 9):
            tk.Button(color_frame, bg=BARVY[i], width=3, height=1,
                      command=lambda n=i: self.pridej_barvu(n)).grid(row=0, column=i-1, padx=2)

        # Náhled aktuálního tipu
        self.canvas_current = tk.Canvas(self.controls_wrapper, width=200, height=40, bg="white")
        self.canvas_current.pack(pady=5)

        btn_box = tk.Frame(self.controls_wrapper)
        btn_box.pack()
        self.check_btn = tk.Button(btn_box, text="ODESLAT TAH", state=tk.DISABLED, 
                                   command=self.proved_duel_tah, bg="#27ae60", fg="white", font=("Arial", 10, "bold"))
        self.check_btn.pack(side=tk.LEFT, padx=10)
        tk.Button(btn_box, text="Smazat", command=self.smaz_vyber).pack(side=tk.LEFT)

    def pridej_barvu(self, n):
        if n not in self.aktualni_tip and len(self.aktualni_tip) < 5:
            self.aktualni_tip.append(n)
            self.prekresli_vyber()
        if len(self.aktualni_tip) == 5:
            self.check_btn.config(state=tk.NORMAL)

    def prekresli_vyber(self):
        self.canvas_current.delete("all")
        for i, cislo in enumerate(self.aktualni_tip):
            self.nakresli_kulicku(self.canvas_current, 25 + (i * 38), 20, cislo, r=12)

    def smaz_vyber(self):
        self.aktualni_tip = []
        self.canvas_current.delete("all")
        self.check_btn.config(state=tk.DISABLED)

    def proved_duel_tah(self):
        self.tah += 1
        
        # 1. TAH HRÁČE
        c_h, b_h = vyhodnot_pokus(self.tajny_kod, self.aktualni_tip)
        self.vykresli_radek(self.canvas_hrac, self.aktualni_tip, c_h, b_h)
        
        # 2. TAH POČÍTAČE (Minimax)
        tip_pc = self.mozek.navrhni_nejlepsi_tip()
        c_p, b_p = vyhodnot_pokus(self.tajny_kod, tip_pc)
        self.mozek.filtruj(tip_pc, (c_p, b_p))
        self.vykresli_radek(self.canvas_pc, tip_pc, c_p, b_p)

        # Kontrola vítězství
        if c_h == 5 and c_p == 5:
            self.ukonci_hru("REMIZA! Oba jste našli kód ve stejném tahu.")
        elif c_h == 5:
            self.ukonci_hru("VYHRÁL JSI! Byl jsi rychlejší než počítač.")
        elif c_p == 5:
            self.ukonci_hru("POČÍTAČ VYHRÁL! Algoritmus byl efektivnější.")
        
        self.smaz_vyber()

    def vykresli_radek(self, canvas, tip, c, b):
        y = 25 + (self.tah - 1) * 40
        canvas.create_text(20, y, text=f"{self.tah}.")
        for i, cislo in enumerate(tip):
            self.nakresli_kulicku(canvas, 55 + (i * 30), y, cislo, r=10)
        canvas.create_text(210, y, text=f"●{c} ○{b}", font=("Arial", 9, "bold"), anchor="w")

    def ukonci_hru(self, zprava):
        self.controls_wrapper.pack_forget()
        end_panel = tk.Frame(self.root, pady=10)
        end_panel.pack()
        tk.Label(end_panel, text=zprava, font=("Arial", 12, "bold")).pack()
        
        btn_box = tk.Frame(end_panel)
        btn_box.pack(pady=5)
        tk.Button(btn_box, text="Hrát znovu", command=self.restart, bg="#3498db", fg="white", width=12).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_box, text="Menu", command=self.root.destroy, width=12).pack(side=tk.LEFT, padx=5)

    def restart(self):
        parent = self.root.master
        self.root.destroy()
        from ui.duel_mode import DuelMode
        DuelMode(tk.Toplevel(parent))