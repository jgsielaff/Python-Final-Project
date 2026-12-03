
import tkinter as tk
import numpy as np
import matplotlib as plt



frame = tk.Frame()
frame.geometry("600x600")
canvas = tk.Canvas(frame, width=400, height=400)

labels = ['Rent', 'Utilities', 'Groceries', 'Transportation', 'Entertainment']
sizes = [750, 200, 300, 150, 100]

fig, ax = plt.subplots()
ax.pie(sizes, labels=labels)

canvas.backends.backend_tkagg.FigureCanvasTkAgg(fig, frame)
canvas.draw()


## def add(num1, num2):
#     return num1 + num2
    
# print("Welcome to the Finance Tracker!")
# num1 = int(input("Enter a number:"))
# num2 = int(input("Enter another number:"))
# result = add(num1, num2)
# print("The sum is:", result)
##