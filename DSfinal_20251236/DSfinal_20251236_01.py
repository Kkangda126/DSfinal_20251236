import tkinter as tk
import math

class DrawableShape():
    def __init__(self, canvas):
        self.canvas = canvas
    
    def draw():
        pass

class Spuare(DrawableShape):
    def __init__(self, x, y, size):
        super().__init__()
        self.x = x
        self.y = y
        self.size = size
    
    def draw(self):
        canvas.create_rectangle(self.x, self.y, self.x + self.size, self.y + self.size)


root = tk.Tk()
root.title("문제 1")
canvas = tk.Canvas(root, width=400, height=300, bg="white")
canvas.pack(pady=6)

var = tk.StringVar(value="rect")

frm = tk.Frame(root); frm.pack(pady=6, anchor="center")


root.mainloop()