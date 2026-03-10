from tkinter import *
from tkinter.colorchooser import askcolor
from tkinter import ttk
import tkinter as tk

root = Tk()
root.title("White Board")
root.geometry("1050x570+150+50")
# Use a named color or a valid hex code.
# "#f0f0f0" is a slightly dimmed white (light gray).
root.configure(bg="#f0f0f0")
root.resizable(False,False)

current_x = 0
current_y = 0
color = 'black'

def locate_xy(work):
    global current_x,current_y
    current_x=work.x
    current_y=work.y

def add_line(work):
    global current_x,current_y

    canvas.create_line((current_x,current_y,work.x,work.y),width=get_current_value(), fill=color, capstyle=ROUND,smooth=True)
    current_x, current_y = work.x, work.y

def show_color(new_color):
    global color
    color = new_color

def new_canvas():
    canvas.delete("all")
    display_pallete()
#icon
image_icon = PhotoImage(file="C:\\Users\\Admin\\Downloads\\python_Projects\\white_dashboard_with_python(tkinter)\\logo.png")
root.iconphoto(False,image_icon)

color_box=PhotoImage(file="C:\\Users\\Admin\\Downloads\\python_Projects\\white_dashboard_with_python(tkinter)\\color section.png")
Label(root,image=color_box,bg="#7a7676").place(x=10,y=20)

eraser=PhotoImage(file="C:\\Users\\Admin\\Downloads\\python_Projects\\white_dashboard_with_python(tkinter)\\eraser.png")
Button(root,image=eraser,bg="#f2f3f5", command=lambda: show_color("white")).place(x=30,y=400)

colors=Canvas(root,bg="#ffffff",width=37,height=300,bd=0)
colors.place(x=30,y=60)

def display_pallete():
    id = colors.create_rectangle((10,10,30,30),fill='black')
    colors.tag_bind(id, '<Button-1>', lambda X: show_color('black'))

    id = colors.create_rectangle((10,40,30,60),fill='gray')
    colors.tag_bind(id, '<Button-1>', lambda X: show_color('gray'))

    id = colors.create_rectangle((10,70,30,90),fill='brown4')
    colors.tag_bind(id, '<Button-1>', lambda X: show_color('brown4'))

    id = colors.create_rectangle((10,100,30,120),fill='red')
    colors.tag_bind(id, '<Button-1>', lambda X: show_color('red'))

    # This rectangle must not overlap the others; use non-overlapping y coordinates.
    id = colors.create_rectangle((10,130,30,150),fill='orange')
    colors.tag_bind(id, '<Button-1>', lambda X: show_color('orange'))

    id = colors.create_rectangle((10,160,30,180),fill='yellow')
    colors.tag_bind(id, '<Button-1>', lambda X: show_color('yellow'))

    id = colors.create_rectangle((10,190,30,210),fill='green')
    colors.tag_bind(id, '<Button-1>', lambda X: show_color('green'))

    id = colors.create_rectangle((10,220,30,240),fill='blue')
    colors.tag_bind(id, '<Button-1>', lambda X: show_color('blue'))

    id = colors.create_rectangle((10,250,30,270),fill='purple')
    colors.tag_bind(id, '<Button-1>', lambda X: show_color('purple'))

display_pallete()

canvas=Canvas(root,width=930,height=500,bg="white",cursor="hand2")
canvas.place(x=100,y=10)

canvas.bind('<Button-1>', locate_xy)
canvas.bind('<B1-Motion>', add_line)

current_value = tk.DoubleVar(value=5)

def get_current_value():
    return current_value.get()

def slider_changed(val):
    value_label.configure(text=f'{current_value.get():.2f}')



slider = ttk.Scale(root, from_=0, to=100, orient='horizontal', command=slider_changed, variable=current_value)
slider.place(x=30, y=530)

#value label
value_label = ttk.Label(root,text=f'{current_value.get():.2f}')
value_label.place(x=30,y=550)

root.mainloop()