import tkinter as tk
from tampilan import Kalkulator

def main():
    root = tk.Tk()
    aplikasi = Kalkulator(root)
    root.mainloop()

if __name__ == "__main__":
    main()
