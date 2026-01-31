import tkinter as tk
from tkinter import messagebox


def check():
    for (r, c), e in cells.items():
        v = e.get()
        if not (v.isdigit() and 1 <= int(v) <= 4):
            return messagebox.showwarning("!", f"Ошибка в {r + 1}:{c + 1}")
    messagebox.showinfo("v", "Готово!")


root = tk.Tk()
cells = {}

for r in range(4):
    for c in range(4):
        px = (4, 1) if c % 2 == 0 and c > 0 else 1
        py = (4, 1) if r % 2 == 0 and r > 0 else 1

        e = tk.Entry(root, width=2, font=('Arial', 20), justify='center')
        e.grid(row=r, column=c, padx=px, pady=py)
        cells[(r, c)] = e

tk.Button(root, text="OK", command=check).grid(row=4, column=0, columnspan=4, sticky="we")
root.mainloop()
