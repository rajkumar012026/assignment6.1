import tkinter as tk
from functools import partial
import tkinter.font as tf
from louis import bold
def on_click(value):
    if value == "Clear":
        user_input.delete(0, 'end')
    elif value == "=":
        try:
            expression = user_input.get()
            expression.replace('x','*')
            result = eval(expression.replace('x','*'))
        except ValueError as e:
            user_input.delete(0, 'end')
            user_input.insert(0, str(e.message))
        else:
            user_input.delete(0, 'end')
            user_input.insert(0,result)
    elif value == 0:
        str = user_input.get()
        if str[-1] == "/":
            pass
        else:
            user_input.insert('end', value)
    else:
        user_input.insert('end', value)
root = tk.Tk()
root.title("Calculator")
cus_font = tf.Font(family='Helvetica', size=20, weight='bold')
user_input = tk.Entry(width=26, font = cus_font,justify='right')
user_input.grid(row=0, column=0, columnspan=4)
# list of buttons
data = [[1, 2, 3, 4], [5, 6, 7, 8],[9, 0, ".", "="],["+","-","x","/"],["%","Clear"]]
for i in data: # Display of buttons
    for j in i:
        if len(i) == 2: #to adjust the button
            btn = tk.Button(root, width=5, height=3, font=bold, text=j, command=partial(on_click, j))
            btn.grid(row=data.index(i)+1, column=(i.index(j))*2, padx=2, pady=2,columnspan=2,sticky="nsew")
        else:
            btn = tk.Button(root, width=5, height=3, font=bold, text=j, command=partial(on_click, j))
            btn.grid(row=data.index(i)+1, column=i.index(j), padx=2, pady=2,columnspan=1,sticky="nsew")
root.mainloop()
