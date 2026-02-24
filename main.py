from tkinter import *
from tkinter import messagebox

root = Tk()
root.geometry("200x200")

def msg():
    messagebox.showwarning("Warning", "A Virus Has Been Detected!")

button = Button(root, text="Scan For Viruses", command=msg, height=3, width=15)

button.place(x=40, y=80)

root.mainloop()