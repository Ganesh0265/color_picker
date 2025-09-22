from tkinter import *
from tkinter import colorchooser

root = Tk()
root.title("Color Picker")
root.geometry("400x400")
# root.iconbitmap(r'C:\Users\ganes\\color.ico')

def pick_color():
    my_color = colorchooser.askcolor()
    if my_color[1]:
        color_label.config(text=f"Selected Color: {my_color[1]}", bg=my_color[1])

pick_btn = Button(root, text="Pick a Color", command=pick_color)
pick_btn.pack(pady=20)

color_label = Label(root, text="Selected Color: None")
color_label.pack(pady=10)

root.mainloop()