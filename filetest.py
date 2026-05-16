import tkinter as tk
from tkinter import ttk
import glob

root=tk.Tk()
root.title("File Viewer")
root.minsize(250, 250)
tabs=ttk.Notebook(root)
tabs.pack(expand=True, fill="both")

txt_files=glob.glob("*.txt")
print(txt_files)
for file in txt_files:
    tabs.add(ttk.Frame(tabs), text=file)

root.mainloop()