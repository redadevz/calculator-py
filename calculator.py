import tkinter as tk
import math

def calculate():
    try:
        expression = entry.get()
        result = eval(expression)
        entry.delete(0, tk.END)
        entry.insert(tk.END, str(result))
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")

def clear():
    entry.delete(0, tk.END)

def square_root():
    try:
        number = float(entry.get())
        result = math.sqrt(number)
        entry.delete(0, tk.END)
        entry.insert(tk.END, str(result))
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")

def calculate_sin():
    try:
        number = float(entry.get())
        result = math.sin(math.radians(number))
        entry.delete(0, tk.END)
        entry.insert(tk.END, str(result))
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")

def calculate_cos():
    try:
        number = float(entry.get())
        result = math.cos(math.radians(number))
        entry.delete(0, tk.END)
        entry.insert(tk.END, str(result))
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")

def calculate_tan():
    try:
        number = float(entry.get())
        result = math.tan(math.radians(number))
        entry.delete(0, tk.END)
        entry.insert(tk.END, str(result))
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")

def calculate_exp():
    try:
        number = float(entry.get())
        result = math.exp(number)
        entry.delete(0, tk.END)
        entry.insert(tk.END, str(result))
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")

def calculate_power_2():
    try:
        number = float(entry.get())
        result = math.pow(number, 2)
        entry.delete(0, tk.END)
        entry.insert(tk.END, str(result))
    except:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")

def on_hover(event):
    event.widget.configure(bg="#FFC107", fg="#000000")

def on_leave(event):
    event.widget.configure(bg="#E0E0E0", fg="#000000")

window = tk.Tk()
window.title("Calculator")
window.configure(bg="#E0E0E0")

# Entry field
entry = tk.Entry(window, width=30, font=("Arial", 16), justify=tk.RIGHT)
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

# Button layout
button_layout = [
    ("7", "8", "9", "/", "sin"),
    ("4", "5", "6", "*", "cos"),
    ("1", "2", "3", "-", "tan"),
    ("0", ".", "=", "+", "√"),
    ("(", ")", "²", "expo", "C")
]

# Create buttons
buttons = []
for row_index, row in enumerate(button_layout):
    button_row = []
    for column_index, content in enumerate(row):
        button = tk.Button(window, text=content, width=5, height=2, font=("Arial", 14), bg="#E0E0E0", bd=0, fg="#000000")
        button.grid(row=row_index + 1, column=column_index, padx=5, pady=5)
        button_row.append(button)
        button.bind("<Enter>", on_hover)
        button.bind("<Leave>", on_leave)
    buttons.append(button_row)

# Customize specific buttons
buttons[3][2].configure(bg="#FF9800", fg="#FFFFFF")  # "=" button
buttons[3][4].configure(bg="#FF9800", fg="#FFFFFF")  # "√" button

# Bind buttons to functions
buttons[0][0].configure(command=lambda: entry.insert(tk.END, "7"))
buttons[0][1].configure(command=lambda: entry.insert(tk.END, "8"))
buttons[0][2].configure(command=lambda: entry.insert(tk.END, "9"))
buttons[0][3].configure(command=lambda: entry.insert(tk.END, "/"))
buttons[0][4].configure(command=calculate_sin)

buttons[1][0].configure(command=lambda: entry.insert(tk.END, "4"))
buttons[1][1].configure(command=lambda: entry.insert(tk.END, "5"))
buttons[1][2].configure(command=lambda: entry.insert(tk.END, "6"))
buttons[1][3].configure(command=lambda: entry.insert(tk.END, "*"))
buttons[1][4].configure(command=calculate_cos)

buttons[2][0].configure(command=lambda: entry.insert(tk.END, "1"))
buttons[2][1].configure(command=lambda: entry.insert(tk.END, "2"))
buttons[2][2].configure(command=lambda: entry.insert(tk.END, "3"))
buttons[2][3].configure(command=lambda: entry.insert(tk.END, "-"))
buttons[2][4].configure(command=calculate_tan)

buttons[3][0].configure(command=lambda: entry.insert(tk.END, "0"))
buttons[3][1].configure(command=lambda: entry.insert(tk.END, "."))
buttons[3][2].configure(command=calculate, bg="#FF9800", fg="#FFFFFF")
buttons[3][3].configure(command=lambda: entry.insert(tk.END, "+"))
buttons[3][4].configure(command=square_root, bg="#FF9800", fg="#FFFFFF")

buttons[4][0].configure(command=lambda: entry.insert(tk.END, "("))
buttons[4][1].configure(command=lambda: entry.insert(tk.END, ")"))
buttons[4][2].configure(command=calculate_power_2)
buttons[4][3].configure(command=calculate_exp)
buttons[4][4].configure(command=clear, bg="#FF9800", fg="#FFFFFF")

window.mainloop()
