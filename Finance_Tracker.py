
import tkinter as tk

class Application(tk.Frame):
   def __init__(self, master=None):
       super().__init__(master)
       self.master = master

       # Set the frame's title
       self.master.title("An Empty Frame")
       self.pack()

app_frame = tk.Tk()
app_frame.geometry("400x400")

app = Application(master=app_frame)
app.mainloop()


## def add(num1, num2):
#     return num1 + num2
    
# print("Welcome to the Finance Tracker!")
# num1 = int(input("Enter a number:"))
# num2 = int(input("Enter another number:"))
# result = add(num1, num2)
# print("The sum is:", result)
##