# Import necessary libraries
from tkinter import *
from tkinter import messagebox

# Setup Tkinter Window
root = Tk()
root.title("Virus Scanner")
root.geometry("200x200")
root.resizable(False, False)
root.configure(bg="black")

# Function for Displaying Warning Message
# This will be called once the button is clicked
# messagebox.showwarning("Window Name", "Text to be displayed")
def msg():
    messagebox.showwarning("Alert", "Stop! Virus Found.")

# Adding Button Widget to Window
button = Button(root, text="Scan for Virus", command=msg)
button.place(x=(200 - button.winfo_reqwidth()) // 2, y=80)


# Entering main event loop
root.mainloop()