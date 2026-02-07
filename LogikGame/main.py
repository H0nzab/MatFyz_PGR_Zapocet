import tkinter as tk
from ui.solo_mode import SoloMode # Musíš vytvořit tyto soubory
from ui.duel_mode import DuelMode
from ui.expert_mode import ExpertMode

class HlavniMenu:
    def __init__(self, root):
        self.root = root
        self.root.title("Logik - Oficiální Aplikace")
        self.root.geometry("400x500")
        
        tk.Label(root, text="HLAVNÍ MENU", font=("Arial", 20)).pack(pady=30)
        
        buttons = [
            ("1. Hádejte sami", "solo"),
            ("2. Expert řešení", "expert"),
            ("3. Duel s počítačem", "duel")
            
        ]

        for text, mode in buttons:
            tk.Button(root, text=text, width=25, height=2,
                      command=lambda m=mode: self.start_hry(m)).pack(pady=10)

    def start_hry(self, rezim):
        nova_hra = tk.Toplevel(self.root)
        if rezim == "solo":
            SoloMode(nova_hra)
        elif rezim == "duel":
            DuelMode(nova_hra)
        elif rezim == "expert":
            ExpertMode(nova_hra)

if __name__ == "__main__":
    root = tk.Tk()
    app = HlavniMenu(root)
    root.mainloop()