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

def tBtnPressed():
    """Operations to be done when the Transaction button is pressed"""
    pass

def cBtnPressed():
    """Operations to be done when the Categories button is pressed"""
    pass

def qBtnPressed():
    """Operations to be done when the Quit button is pressed"""
    pass

def main():
    ### Ensures the correct variables are used when called ###
    global categories
    global transactions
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
        open("income.txt", "x").close() #file created

    ### Create a Miscellaneous category if there is leftover income ###
    sum = 0
    for key in categories:
        sum += categories[key]

    misc = income - sum
    categories["Misc."] = misc

    #### Matplotlib & Tkinter Setup ####
    root = tk.Tk()


    frame = tk.Frame(root)
    label = tk.Label(text = "Finance Tracker")
    label.config(font=("Arial", 24))
    label.pack()

    figure = Figure()
    chart = figure.add_subplot(111)

    labels = categories.keys()
    sizes = categories.values()
    if (len(sizes) > 0):
        chart.pie(sizes, labels=labels)
    else: #In case there are no categories yet
        chart.pie([1], labels=["No categories"])

    canvas = FigureCanvasTkAgg(figure, master=frame)
    canvas.draw()
    canvas.get_tk_widget().pack(pady=10)

    frame.pack()

    #### Buttons ####
    homeButton = tk.Button(frame, text = "Home")
    homeButton.pack(pady=10)
    transactionButton = tk.Button(frame, text = "Transactions")
    transactionButton.pack(pady=10)
    categoryButton = tk.Button(frame, text = "Edit Categories")
    categoryButton.pack(pady=10)
    quitButton = tk.Button(frame, text = "Save & Quit")
    quitButton.pack(pady=10)

    root.mainloop()

## root = tk.Tk()
# frame = tk.Frame(root)
# frame.title("Finance Tracker")
# frame.geometry("600x600")

# figure = Figure()
# chart = figure.add_subplot(111)
# chart.pie([750, 200, 300, 150, 100], labels=['Rent', 'Utilities', 'Groceries', 'Transportation', 'Entertainment'])

# canvas = FigureCanvasTkAgg(figure, master=frame)
# canvas.get_tk_widget().pack(pady=10)
# canvas.draw()


# frame.pack()
## root.mainloop()

## frame = tk.Tk()
# frame.geometry("600x600")
# canvas = tk.Canvas(frame, bg="white", width=600, height=600)

# labels = ['Rent', 'Utilities', 'Groceries', 'Transportation', 'Entertainment']
# sizes = [750, 200, 300, 150, 100]

# canvas.pack(pady=10)
# button = canvas.create_rectangle(50, 450, 200, 550, fill="green", outline="black")

# chart = plt.pie(sizes)
# #plt.show()
# canvas.insert(0, chart)

## frame.mainloop()

if __name__ == "__main__":
    main()
