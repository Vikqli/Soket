import tkinter as tk
from tkinter import ttk

def convert():
    try:
        v = float(entry.get())
        f, t = from_combo.get(), to_combo.get()

        if f == "Фаренгейт":
            c = (v - 32) * 5 / 9
        elif f == "Кельвин":
            c = v - 273.15
        else:
            c = v

        if t == "Фаренгейт":
            r = c * 9 / 5 + 32
        elif t == "Кельвин":
            r = c + 273.15
        else:
            r = c

        sym = {"Цельсий": "°C", "Фаренгейт": "°F", "Кельвин": "K"}
        result_label.config(text=f"{r:.2f} {sym[t]}", fg="#27ae60", bg="#ffffff")
        btn.config(bg="#c44569");
        root.after(200, lambda: btn.config(bg="#f7c8d1"))
    except:
        result_label.config(text="Ошибка!", fg="#e74c3c", bg="#ffffff")

root = tk.Tk()
root.title("Конвертер температуры")
root.configure(bg="#f5e6d3")
root.geometry("450x420")

tk.Label(root, text="КОНВЕРТЕР", font=("Segoe UI", 18, "bold"), bg="#f5e6d3", fg="#8b5e3c").pack(pady=15)
entry = tk.Entry(root, font=("Segoe UI", 14), justify="center", bg="white", width=12)
entry.pack(pady=5)
entry.focus()

frame = tk.Frame(root, bg="#f5e6d3")
frame.pack(pady=15)

from_combo = ttk.Combobox(frame, values=["Цельсий", "Фаренгейт", "Кельвин"], width=12, state="readonly")
from_combo.grid(row=0, column=0, padx=10);
from_combo.set("Цельсий")

to_combo = ttk.Combobox(frame, values=["Цельсий", "Фаренгейт", "Кельвин"], width=12, state="readonly")
to_combo.grid(row=0, column=1, padx=10);
to_combo.set("Кельвин")

btn = tk.Button(root, text="КОНВЕРТИРОВАТЬ", font=("Segoe UI", 11, "bold"), bg="#f7c8d1", fg="#8b5e3c",
                command=convert, width=22)
btn.pack(pady=15, ipady=8)

res_frame = tk.Frame(root, bg="white", relief="solid", bd=2)
res_frame.pack(pady=15, padx=40, fill="x")
result_label = tk.Label(res_frame, text="---", font=("Segoe UI", 26, "bold"), bg="white", fg="#27ae60", height=2)
result_label.pack()

root.bind("<Return>", lambda e: convert())
root.mainloop()