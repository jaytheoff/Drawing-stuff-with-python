import turtle
import time
from tkinter import *
from tkinter import ttk

window = Tk()
window.title("Turtle Drawer")

run=FALSE

def draw_pentagon(t, size):
    for _ in range(8):
        t.forward(size)
        t.right(90)
        t.left(45)  
        window.title("pentagon Drawing")

def draw_square(t, size):
    for _ in range(4):
        t.forward(size)  
        t.right(90)
    window.title("square Drawing")

def draw_triangle(t , size):
    for _ in range(3):
        t.forward(size)
        t.left(120)
    window.title("triangle Drawing")

while run==FALSE:
    draw_pentagon(turtle, 100)
    time.sleep(0.5)
    draw_square(turtle, 100)
    time.sleep(0.5)
    draw_triangle(turtle, 100)