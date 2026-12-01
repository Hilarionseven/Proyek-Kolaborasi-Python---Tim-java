
import tkinter as tk
from operasi import hitung


class Kalkulator:
    def __init__(self, root):
        self.root = root
        self.root.title("Prototype Kalkulator")
        self.root.geometry("320x450")
        self.root.resizable(False, False)

        self.ekspresi = ""

        # Layar kalkulator
        self.layar = tk.Entry(
            root,
            font=("Arial", 24),
            justify="right",
            state="readonly"
        )
        self.layar.pack(
            padx=10,
            pady=20,
            fill="x",
            ipady=10
        )

        # Daftar tombol kalkulator
        tombol = [
            ["C", "⌫", "/", "*"],
            ["7", "8", "9", "-"],
            ["4", "5", "6", "+"],
            ["1", "2", "3", "="],
            ["0", ".", "(", ")"]
        ]

        # Membuat tombol secara otomatis
        for baris in tombol:
            frame = tk.Frame(root)
            frame.pack(expand=True, fill="both")

            for teks in baris:
                tombol_baru = tk.Button(
                    frame,
                    text=teks,
                    font=("Arial", 16),
                    command=lambda nilai=teks:
                    self.klik(nilai)
                )

                tombol_baru.pack(
                    side="left",
                    expand=True,
                    fill="both",
                    padx=2,
                    pady=2
                )

    def tampilkan(self):
        self.layar.config(state="normal")
        self.layar.delete(0, tk.END)
        self.layar.insert(0, self.ekspresi)
        self.layar.config(state="readonly")

    def klik(self, nilai):
        if nilai == "C":
            self.ekspresi = ""

        elif nilai == "⌫":
            self.ekspresi = self.ekspresi[:-1]

        elif nilai == "=":
            hasil = hitung(self.ekspresi)
            self.ekspresi = str(hasil)

        else:
            if self.ekspresi in ["Error", "Tidak bisa dibagi 0"]:
                self.ekspresi = ""

            self.ekspresi += nilai

        self.tampilkan()
