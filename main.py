import tkinter as tk
from tkinter import messagebox

# Create main window
root = tk.Tk()
root.title("Simple Calculator")
root.geometry("400x400")
root.resizable(False, False)

# Entry field for input
expression = ""
entry_text = tk.StringVar()

def press(num):
    global expression
    expression += str(num)
    entry_text.set(expression)

def clear():
    global expression
    expression = ""
    entry_text.set("")

def equal():
    global expression
    try:
        result = str(eval(expression))
        entry_text.set(result)
        expression = result
    except:
        messagebox.showerror("Error", "Invalid Input")
        expression = ""
        entry_text.set("")

# UI layout
entry = tk.Entry(root, textvariable=entry_text, font=('Arial', 20), bd=10, relief=tk.RIDGE, justify='right')
entry.grid(row=0, column=0, columnspan=4, ipadx=8, ipady=8)

buttons = [
    ('7',1,0), ('8',1,1), ('9',1,2), ('/',1,3),
    ('4',2,0), ('5',2,1), ('6',2,2), ('*',2,3),
    ('1',3,0), ('2',3,1), ('3',3,2), ('-',3,3),
    ('0',4,0), ('.',4,1), ('=',4,2), ('+',4,3),
]

for (text, row, col) in buttons:
    if text == "=":
        tk.Button(root, text=text, width=7, height=3, bg="lightgreen", command=equal).grid(row=row, column=col, padx=5, pady=5)
    else:
        tk.Button(root, text=text, width=5, height=2, command=lambda t=text: press(t)).grid(row=row, column=col, padx=5, pady=5)

# Clear button
tk.Button(root, text="C", width=23, height=2, bg="lightcoral", command=clear).grid(row=5, column=0, columnspan=4, padx=5, pady=5)

root.mainloop()
