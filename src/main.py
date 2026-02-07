#Tady se dá generovat sada čísel:
#https://www.calculatorsoup.com/calculators/statistics/random-number-generator.php
import tkinter as tk
from gui import LogikGUI

def spust_aplikaci():
    root = tk.Tk()
    # Tady propojíme okno s naší třídou v gui.py
    app = LogikGUI(root)
    # Tato řádka drží okno otevřené
    root.mainloop()

if __name__ == "__main__":
    spust_aplikaci()