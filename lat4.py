import tkinter as tk
import time

root = tk.Tk()
root.title("Love Letter 💌")
root.geometry("600x400")
root.config(bg="#ffe6f2")  # warna pastel pink

canvas = tk.Canvas(root, bg="#fff0f5", highlightthickness=0)
canvas.pack(fill="both", expand=True, padx=30, pady=30)

text_widget = tk.Label(canvas, text="", font=("Courier New", 12), bg="#fff0f5", justify="left", anchor="nw")
text_widget.pack(padx=20, pady=20, fill="both", expand=True)

# Isi suratnya
message = """Dear V 💖,

You probably don’t know this,
but every time you talk about something geeky,
I end up smiling like an idiot.

There’s something about your calm energy
that makes me feel safe — and seen.

If this letter ever reaches you,
just know: you’re quietly adored.

Love,
K💌
"""


def type_text(i=0):
    if i < len(message):
        text_widget.config(text=message[:i+1])
        root.after(50, type_text, i+1)  # kecepatan ngetik
    else:
        # Setelah selesai ngetik, tambahin sedikit efek
        text_widget.config(fg="deeppink")

type_text()


root.mainloop()
