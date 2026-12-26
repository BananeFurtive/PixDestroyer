import tkinter as tk
from tkinter import scrolledtext

import console


root = tk.Tk()
root.title("Pix Destroyer")
root.geometry("650x500")

log_area = scrolledtext.ScrolledText(root)
log_area.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
console.root = root
console.log_area = log_area

frame = tk.Frame(root)
frame.pack()

btn_start = tk.Button(frame, text="Démarrer", command=console.start_bot)
btn_continue = tk.Button(frame, text="Continuer", command=console.continuer)
btn_stop = tk.Button(frame, text="STOP", command=console.stop_bot)
btn_mode = tk.Button(frame, text="Main Pc", command=lambda: console.switch_mode(btn_mode))
theme_button = tk.Button(
    frame,
    text="Mode sombre",
    command=lambda: console.toggle_theme(
        root,
        frame,
        log_area,
        theme_button,
        buttons,
    ),
)

btn_start.grid(row=0, column=0, padx=5)
btn_continue.grid(row=0, column=1, padx=5)
btn_stop.grid(row=0, column=2, padx=5)
btn_mode.grid(row=0, column=3, padx=5)
theme_button.grid(row=0, column=4, padx=5)

buttons = [btn_start, btn_continue, btn_stop, btn_mode, theme_button]


def start():
    root.mainloop()
