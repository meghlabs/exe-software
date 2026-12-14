"""MeghLabs Notes - simple Windows desktop app.
Build EXE: pip install pyinstaller && pyinstaller --onefile --windowed app.py
"""
import tkinter as tk
from tkinter import messagebox
import os

FILE = os.path.join(os.path.expanduser("~"), "meghlabs-notes.txt")

root = tk.Tk()
root.title("MeghLabs Notes")
root.geometry("520x420")

text = tk.Text(root, font=("Segoe UI", 12), wrap="word")
text.pack(fill="both", expand=True, padx=12, pady=12)

if os.path.exists(FILE):
    text.insert("1.0", open(FILE, encoding="utf-8").read())

def save():
    open(FILE, "w", encoding="utf-8").write(text.get("1.0", "end"))
    messagebox.showinfo("MeghLabs", "Saved!")

tk.Button(root, text="Save Note", command=save, font=("Segoe UI", 12, "bold")).pack(pady=8)
root.mainloop()
