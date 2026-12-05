
import tkinter as tk
import numpy as np
import matplotlib.pyplot as plt



frame = tk.Tk()
frame.geometry("600x600")
canvas = tk.Canvas(frame, bg="white", width=600, height=600)

labels = ['Rent', 'Utilities', 'Groceries', 'Transportation', 'Entertainment']
sizes = [750, 200, 300, 150, 100]

canvas.pack(pady=10)
button = canvas.create_rectangle(50, 450, 200, 550, fill="green", outline="black")

chart = plt.pie(sizes)
#plt.show()


frame.mainloop()




## def add(num1, num2):
#     return num1 + num2
    
# print("Welcome to the Finance Tracker!")
# num1 = int(input("Enter a number:"))
# num2 = int(input("Enter another number:"))
# result = add(num1, num2)
# print("The sum is:", result)
##