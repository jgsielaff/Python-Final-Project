import tkinter as tk
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import os

class Transaction:
    def __init__(self, amount, category):
        """amount: The amount in dollars that the transaction is.
            category: The category in the budget that the transaction was made under."""
        self.amount = amount
        self.category = category

    def needMisc(self, value):
        self.amount = value
    

### Global Variables ###
categories = {} #Dictionary used for categories and their corresponding budgets
transactions = [] #List for storing transactions the user makes
income = 0 #User's monthly income


### TKinter Matplotlib Setup ###
root = -1
frame = -1
title = -1
figure = -1
canvas = -1
widget = -1

def hbtnPressed():
    """Opertaions to be done when the home button is pressed, or when program starts up."""
    global root
    global frame
    global title
    global figure
    global canvas
    global income
    #### Check for categories.txt file ####   
    if os.path.exists("categories.txt"):
        file = open("categories.txt", "r")
        for line in file:
            divider = line.find("|")
            categories[line[0:divider]] = float(line[divider + 1:len(line)]) #grab the label and pair it with its numeric value
        file.close()
    else:
        open("categories.txt", "x").close() #file created

    #### Check for transactions.txt file ####
    if os.path.exists("transactions.txt"):
        file = open("transactions.txt", "r")
        for line in file:
            transactions.append(float(line)) #add the data to the list
        file.close()
    else:
        open("transactions.txt", "x").close() #file created

    if os.path.exists("income.txt"):
        file = open("income.txt", "r")
        income = float(file.read()) #store the income
        file.close()
    else:
        file = open("income.txt", "w") #file created and write a placeholder value to it to avoid errors
        file.write("1.00")
        file.close()

    root = tk.Tk() #Opens tk window
    frame = tk.Frame(root) #Adds frame to root allowing for graphics
    title = tk.Label(text = "Finance Tracker") #Title on root window
    title.config(font=("Arial", 24))
    figure = Figure()
    canvas = FigureCanvasTkAgg(figure, master = root)


def tBtnPressed():
    """Operations to be done when the Transaction button is pressed"""

    pass

def cBtnPressed():
    """Operations to be done when the Categories button is pressed"""
    removePieChart()
    categories.pop("Misc")
    keys = []
    vals = []
    for key, value in categories:
        keys.append(key)
        vals.append(value)

    for i in range(0, len(keys)): #Display all the categories for the user
        tk.Label(text = keys[i], x = 50, y = (50 * i) + 50).pack()
        tk.Label(text = vals[i], x = 100, y = (50 * i) + 50).pack()
        if (i == (len(keys) - 1)):
            tk.Entry(master = root)
            tk.Entry(master = root)


    
def qBtnPressed():
    """Operations to be done when the Quit button is pressed"""
    pass

def createPieChart(values, labels=None):
    global widget
    global figure
    global canvas
    figure.add_subplot(111).pie(values, labels=labels)
    canvas = FigureCanvasTkAgg(figure, master=frame)
    canvas.draw()
    widget = canvas.get_tk_widget().pack(pady=10)

def removePieChart():
    widget.pack_forget()
    



def main():
    ### Ensures the correct variables are used when called ###
    global categories
    global transactions
    global income
    
        

    ### Create a Miscellaneous category if there is leftover income ###
    sum = 0
    for key in categories:
        sum += categories[key]

    misc = income - sum
    categories["Misc"] = misc

    #### Matplotlib & Tkinter Setup ####
    
    

    labels = categories.keys()
    sizes = categories.values()
    if (len(sizes) > 0):
        chart.pie(sizes, labels=labels)
    else: #In case there are no categories yet
        chart.pie([1], labels=["No categories"])

    

    frame.pack()

    #### Buttons ####
    homeButton = tk.Button(frame, text = "Home").pack(pady = 10)
    transactionButton = tk.Button(frame, text = "Transactions", command = tBtnPressed).pack(pady = 10)
    categoryButton = tk.Button(frame, text = "Edit Categories", command = cBtnPressed).pack(pady = 10)
    quitButton = tk.Button(frame, text = "Save & Quit", command = qBtnPressed).pack(pady = 10)

    root.mainloop()



if __name__ == "__main__":
    main()
