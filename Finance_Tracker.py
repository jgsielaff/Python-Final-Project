
import tkinter as tk
import numpy as np
import matplotlib.pyplot as plt


def main():
    frame = tk.Tk()
    frame.geometry("600x600")
    canvas = tk.Canvas(frame, bg="white", width=600, height=600)

    labels = ['Rent', 'Utilities', 'Groceries', 'Transportation', 'Entertainment']
    sizes = [750, 200, 300, 150, 100]

    canvas.pack(pady=10)
    button = canvas.create_rectangle(50, 450, 200, 550, fill="green", outline="black")

    chart = plt.pie(sizes)
    #plt.show()
    canvas.insert(0, chart)

    frame.mainloop()


if __name__ == "__main__":
    main()
