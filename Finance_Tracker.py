import tkinter as tk
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import os
import math

class Transaction:
    def __init__(self, amount, category):
        """amount: The amount in dollars that the transaction is.
            category: The category in the budget that the transaction was made under.
            date: The date the transaction was made."""
        self.amount = amount
        self.category = category
    

### Global Variables ###
categories = {} #Dictionary used for categories and their corresponding budgets
transactions = [] #List for storing transactions the user makes
income = 'nan' #User's monthly income

def clearFrame(reset):
    for widget in frame.winfo_children():
        widget.destroy()

    if (reset == True): # Brings back the main menu
        tk.Button(master = frame, text = "View Chart", command = categoryMenu).pack(pady = 10)
        root.mainloop()


def displayPieChart(key):
    sum = 0
    print(transactions)
    print(categories)
    for t in transactions:
        if (t.category == key):
            sum += t.amount
            print("Transaction Amount: " + str(t.amount) + "\nSum: " + str(sum))
    plt.pie([sum, categories[key] - sum], labels = ["Spent:\n$" + str(sum), "Remaining:\n$" + str(categories[key] - sum)])
    plt.show()
    
    clearFrame(True)
    

def categoryMenu():
    #First, clear screen
    clearFrame(False)
    keys = categories.keys()
    for key in keys:
        tk.Button(master = frame, text = key, command = lambda: displayPieChart(key)).pack(pady = 10) ### POTENTIAL PROBLEM: believe the last button is being pressed no matter which one actually is

def displayCategories():
    clearFrame(False)
    for key, val in categories:
        tk.Label(master = frame, text = key + ": " + str(val))
    

### Check for categories.txt file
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
        divider = line.find("|")
        transactions.append(Transaction(float(line[divider + 1:len(line)]), line[0:divider])) #add a transaction to the list
    file.close()
else:
    open("transactions.txt", "x").close() #file created

### Check for income.txt file
if os.path.exists("income.txt"):
    file = open("income.txt", "r")
    income = float(file.read()) #store the income
    file.close()
else:
    while (math.isnan(float(income)) == True): #User does not have income entered yet, so have them enter it without errors
        try:
            income = float(input("Hello, welcome to Finance Tracker. Please enter your monthly income (number only):"))
        except ValueError:
            income = 'nan'
            print("Sorry, that's not a valid input. please type a number.")
        
    print("Success")

    file = open("income.txt", "w") #file created and write a placeholder value to it to avoid errors
    file.write(str(income))
    file.close()

#Open tkinter
root = tk.Tk()
root.geometry("800x800")
frame = tk.Frame(master = root)
frame.pack()

tk.Button(master = frame, text = "View Chart", command = categoryMenu).pack(pady = 10)
tk.Button(master = frame, text = "View Categories", command = displayCategories).pack(pady = 10)


root.mainloop()    




# chart = None #The chart, None is default placeholder
# root = None
# frame = None
# widget = None
# status = "c" #"c" is category, and "t" is transaction. Different ways to view pie chart


# def sBtnPressed():
#     """Switch to other pie chart when switch button is pressed."""
#     print("Switch View Pressed")
#     global transactions
#     global income
#     global frame
#     global status
#     global chart
#     global widget
#     widget.pack_forget()
#     values = []
#     labels = []
#     sum = 0
#     if (status == "c"): #Change pie chart to show money spent out of total income, if it is currently showing categories
#         for t in transactions:
#             sum += t.amount
#         values.append(sum)
#         values.append(income - sum)
#         labels.append("Spent:\n$" + str(sum))
#         labels.append("Remaining:\n$" + str(income - sum))
#         status = "t"
#     else: #Change pie chart to show each budget category, if it is currently showing total transactions
#         for key, val in categories:
#             values.append(val)
#             labels.append(key + ":\n$" + str(val))
#         status = "c"
#     ### Recreate the pie chart with the new data
#     figure = Figure()
#     ax = figure.add_subplot(111)
#     ax.pie(values, labels=labels)
#     canvas = FigureCanvasTkAgg(figure, master=frame).get_tk_widget().pack(pady=10)
#     chart = canvas
#     frame.pack()
#     root.mainloop()

        


# def tBtnPressed():
#     """Operations to be done when the Transaction button is pressed"""

#     pass

# def cBtnPressed():
#     """Operations to be done when the Categories button is pressed"""
#     pass

# def rBtnPressed():
#     """"""
#     pass
    
# def qBtnPressed():
#     """Operations to be done when the Quit button is pressed"""
#     pass
    




# def main():
#     ### Ensures the correct variables are used when called ###
#     global categories
#     global transactions
#     global income
#     global chart
#     global widget
#     #### Check for categories.txt file ####   
#     if os.path.exists("categories.txt"):
#         file = open("categories.txt", "r")
#         for line in file:
#             divider = line.find("|")
#             categories[line[0:divider]] = float(line[divider + 1:len(line)]) #grab the label and pair it with its numeric value
#         file.close()
#     else:
#         open("categories.txt", "x").close() #file created

#     #### Check for transactions.txt file ####
#     if os.path.exists("transactions.txt"):
#         file = open("transactions.txt", "r")
#         for line in file:
#             divider = line.find("|")
#             transactions.append(Transaction(float(line[divider + 1:len(line)]), line[0:divider])) #add a transaction to the list
#         file.close()
#     else:
#         open("transactions.txt", "x").close() #file created

#     if os.path.exists("income.txt"):
#         file = open("income.txt", "r")
#         income = float(file.read()) #store the income
#         file.close()
#     else:
#         file = open("income.txt", "w") #file created and write a placeholder value to it to avoid errors
#         file.write("1.00")
#         file.close()

#     ### Setup tkinter and Matplotlib ###
#     root = tk.Tk() #Opens tk window
#     frame = tk.Frame(root) #Adds frame to root allowing for graphics
#     title = tk.Label(text = "Finance Tracker") #Title on root window
#     title.config(font=("Arial", 24))
#     title.pack()
#     figure = Figure()

#     values = [] #For pie chart
#     labels = [] #For pie chart

#     if (len(categories) > 0):
#         values = categories.values()
#         labels = categories.keys()
#     else:
#         values.append(1.00)
#         labels.append("No data")

#     ax = figure.add_subplot(111)
#     ax.pie(values, labels=labels) #Create pie chart
#     canvas = FigureCanvasTkAgg(figure, master=frame).get_tk_widget().pack(pady=10)

#     chart = canvas
#     chart.draw()
#     widget = chart.get_tk_widget().pack()
   
#     ### Buttons ###
#     switchButton = tk.Button(frame, text = "Switch View", command = sBtnPressed).pack(pady = 10)
#     transactionButton = tk.Button(frame, text = "Add Transaction", command = tBtnPressed).pack(pady = 10)
#     addButton = tk.Button(frame, text = "Add/Edit Category", command = cBtnPressed).pack(pady = 10)
#     removeButton = tk.Button(frame, text = "Remove Category", command = rBtnPressed).pack(pady = 10)
#     quitButton = tk.Button(frame, text = "Save & Quit", command = qBtnPressed).pack(pady = 10)

#     frame.pack()
#     root.mainloop()

    



# if __name__ == "__main__":
#     main()
