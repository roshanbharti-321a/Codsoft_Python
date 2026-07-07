from tkinter import *

# Create window
root = Tk()
root.title("Simple Calculator")
root.geometry("350x500")
root.resizable(False, False)

# Entry field
entry = Entry(root, font=("Arial", 20), bd=10, relief=RIDGE, justify="right")
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=20)

# Function to insert value
def click(value):
    entry.insert(END, value)

# Function to clear screen
def clear():
    entry.delete(0, END)

# Function to calculate
def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, END)
        entry.insert(END, result)
    except:
        entry.delete(0, END)
        entry.insert(END, "Error")

# Button layout
buttons = [
    ('7',1,0), ('8',1,1), ('9',1,2), ('/',1,3),
    ('4',2,0), ('5',2,1), ('6',2,2), ('*',2,3),
    ('1',3,0), ('2',3,1), ('3',3,2), ('-',3,3),
    ('0',4,0), ('.',4,1), ('+',4,2), ('=',4,3),
]

# Create number and operator buttons
for (text, row, col) in buttons:
    if text == "=":
        Button(root, text=text, width=8, height=3,
               font=("Arial", 12),
               command=calculate).grid(row=row, column=col, padx=5, pady=5)
    else:
        Button(root, text=text, width=8, height=3,
               font=("Arial", 12),
               command=lambda t=text: click(t)).grid(row=row, column=col, padx=5, pady=5)

# Clear button
Button(root, text="Clear", width=35, height=2,
       font=("Arial", 12),
       command=clear).grid(row=5, column=0, columnspan=4, padx=5, pady=10)

root.mainloop()