from tkinter import *

def on_click():
    print("Button clicked!")

root = Tk()
root.title("Test Window")
button = Button(root, text="Click Me", command=on_click)
button.pack(pady=20)
root.mainloop()
