
import tkinter as tk
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
#from matplotlib.figure import Figure


root = tk.Tk()
fig, ax = plt.subplots()

frame = tk.Frame(root)
label = tk.Label(text = "Finance Tracker")
label.config(font=("Arial", 24))
label.pack()

canvas = FigureCanvasTkAgg(fig, master=frame)
canvas.get_tk_widget().pack()

frame.pack()

##tk.Button(frame, text = "Transactions", command = p)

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


