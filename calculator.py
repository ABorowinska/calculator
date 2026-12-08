import tkinter as tk

def add(number1,number2):
    return number1+number2

def substraction(number1,number2):
    return number1-number2

def multiplication(number1,number2):
    return number1*number2

def division(number1,number2):
    result=number1/number2
    return result

def providing_a_number(field):
    try:
        a=float(field.get())
        return a
    except ValueError:
        result_label.config(text="Incorrect numbers!")

def clear(field):
    field.delete(0, tk.END)

def clear_clicked():
    clear(field1)
    clear(field2)
    result_label.config(text="")

def add_clicked():
    a = providing_a_number(field1)
    b= providing_a_number(field2)

    if a is None or b is None:
        return

    result = add(a,b)
    result_label.config(text=f"{result}") 

def subtract_clicked():
    a = providing_a_number(field1)
    b = providing_a_number(field2)

    if a is None or b is None:
        return

    result = substraction(a,b)
    result_label.config(text=f"{result}") 

def multiplication_cliked():
    a = providing_a_number(field1)
    b = providing_a_number(field2)

    if a is None or b is None:
     return

    result = multiplication(a,b)
    result_label.config(text=f"{result}") 

def division_cliked():
    try:    
        a = providing_a_number(field1)
        b = providing_a_number(field2)

        if a is None or b is None:
            return
        
        result = division(a,b)
        result_label.config(text=f"{result}") 

    except ZeroDivisionError:
        result_label.config(text="Division by 0 is not allowed!")

window = tk.Tk()
window.title("Calculator")
window.geometry("320x230")    
window.resizable(False, False)


font_config = ("Arial", 16)
calculator_bg="#522196"
field_bg="#5FBBEF"
button_bg="#CD2382"
font_color="#FFDDBD"
result_bg="#5c71dd"

window.config(bg=calculator_bg)

field1 = tk.Entry(window,width=10, font=font_config, relief="flat", bg=field_bg,fg=font_color, insertbackground=font_color)
field2 = tk.Entry(window,width=10, font=font_config, relief="flat", bg=field_bg,fg=font_color, insertbackground=font_color)
add_button = tk.Button(window, text="+", command=add_clicked,width=10, font=font_config, relief="flat", bg=button_bg, fg=font_color)
sub_button = tk.Button(window, text="-", command=subtract_clicked,width=10, font=font_config, relief="flat", bg=button_bg, fg=font_color)
multi_button = tk.Button(window, text="×", command=multiplication_cliked,width=10, font=font_config, relief="flat", bg=button_bg, fg=font_color)
division_button = tk.Button(window, text="÷", command=division_cliked,width=10, font=font_config,relief="flat", bg=button_bg, fg=font_color)
result_label = tk.Label(window,width=10, font=font_config, text="Result: ", relief="flat", bg=result_bg, fg=font_color)
delete_button = tk.Button(window,text="C", command=clear_clicked,width=10, font=font_config, relief="flat", bg=button_bg, fg=font_color)

for i in range(4):
    window.columnconfigure(i, weight=1)

field1.grid(row=0, column=0, columnspan=2,padx=5, pady=5)
field2.grid(row=0, column=2, columnspan=2,padx=5, pady=5)
add_button.grid(row=1, column=0,padx=5, pady=5,sticky="nsew")
sub_button.grid(row=1, column=1,padx=5, pady=5,sticky="nsew")
multi_button.grid(row=1, column=2,padx=5, pady=5,sticky="nsew")
division_button.grid(row=1, column=3,padx=5, pady=5,sticky="nsew")
result_label.grid(row=2, column=0, columnspan=4,padx=5, pady=5,sticky="nsew")
delete_button.grid(row=3, column=0,columnspan=4,padx=5, pady=5,sticky="nsew")


window.mainloop()