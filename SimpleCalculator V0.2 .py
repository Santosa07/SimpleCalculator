import tkinter as tk
from tkinter import *
from tkinter import ttk

#Main Window
window = tk.Tk()
window.title("Simple Calculator V0.2")
window.geometry('140x240')
window.minsize(140,240)
window.maxsize(240,240)
window.configure(bg='darkgray')

#Input Frame
input_frame = Frame(window)
input_frame.configure(bg='gray')
input_frame.grid(padx=10 ,pady=10, sticky='nsew')

#Input Variables
FORMULA = tk.StringVar()

#Result Variable
RESULT = tk.StringVar()

#Formula Display Input
Formula_label = Label(input_frame, text="Formula:", bg='gray', fg='white')
Formula_label.grid(row=0, column=0, padx=2, pady=2, columnspan=6) 
Formula_Display = Label(input_frame, textvariable=FORMULA, bg='white', fg='black')
Formula_Display.grid(row=1, column=0, padx=2, pady=2, columnspan=6, sticky='we')

#Result Display
Result_label = Label(input_frame, text="Result:", bg='gray', fg='white')
Result_label.grid(row=2, column=0, padx=2, pady=2, columnspan=6)
Result_display = Label(input_frame, textvariable=RESULT, bg='white', fg='black')
Result_display.grid(row=3, column=0, padx=2, pady=2, columnspan=6, sticky='we')

#Calculate Function
def calculate_result():
    try:
        formula = FORMULA.get()
        result = eval(formula)
        RESULT.set(str(result))
        FORMULA.set("")
    except Exception as e:
        RESULT.set(f"Error: {str(e)}")
        FORMULA.set("")

#Number1 Button
Number1_Button = Button(input_frame, text="1", bg='darkgray', fg='black', command=lambda: FORMULA.set(FORMULA.get() + "1"))
Number1_Button.grid(row=4, column=1, padx=2, pady=2)

#Number2 Button
Number2_Button = Button(input_frame, text="2", bg='darkgray', fg='black', command=lambda: FORMULA.set(FORMULA.get() + "2"))
Number2_Button.grid(row=4, column=2, padx=2, pady=2)

#Number3 Button
Number3_Button = Button(input_frame, text="3", bg='darkgray', fg='black', command=lambda: FORMULA.set(FORMULA.get() + "3"))
Number3_Button.grid(row=4, column=3, padx=2, pady=2)

#Number4 Button
Number4_Button = Button(input_frame, text="4", bg='darkgray', fg='black', command=lambda: FORMULA.set(FORMULA.get() + "4"))
Number4_Button.grid(row=5, column=1, padx=2, pady=2)

#Number5 Button
Number5_Button = Button(input_frame, text="5", bg='darkgray', fg='black', command=lambda: FORMULA.set(FORMULA.get() + "5"))
Number5_Button.grid(row=5, column=2, padx=2, pady=2)

#Number6 Button
Number6_Button = Button(input_frame, text="6", bg='darkgray', fg='black', command=lambda: FORMULA.set(FORMULA.get() + "6"))
Number6_Button.grid(row=5, column=3, padx=2, pady=2)

#Number7 Button
Number7_Button = Button(input_frame, text="7", bg='darkgray', fg='black', command=lambda: FORMULA.set(FORMULA.get() + "7"))
Number7_Button.grid(row=6, column=1, padx=2, pady=2)

#Number8 Button
Number8_Button = Button(input_frame, text="8", bg='darkgray', fg='black', command=lambda: FORMULA.set(FORMULA.get() + "8"))
Number8_Button.grid(row=6, column=2, padx=2, pady=2)

#Number9 Button
Number9_Button = Button(input_frame, text="9", bg='darkgray', fg='black', command=lambda: FORMULA.set(FORMULA.get() + "9"))
Number9_Button.grid(row=6, column=3, padx=2, pady=2)

#Number0 Button
Number0_Button = Button(input_frame, text="0", bg='darkgray', fg='black', command=lambda: FORMULA.set(FORMULA.get() + "0"))
Number0_Button.grid(row=7, column=2, padx=2, pady=2)

#Dot Button
Dot_Button = Button(input_frame, text=".", bg='darkgray', fg='black', command=lambda: FORMULA.set(FORMULA.get() + "."))
Dot_Button.grid(row=7, column=3, padx=2, pady=2)

#Backspace Button
Backspace_Button = Button(input_frame, text="⌫", bg='darkgray', fg='black', command=lambda: FORMULA.set(FORMULA.get()[:-1]))
Backspace_Button.grid(row=7, column=1, padx=2, pady=2)

#Sum Button
Sum_Button = Button(input_frame, text="+", bg='darkgray', fg='black', command=lambda: FORMULA.set(FORMULA.get() + "+"))
Sum_Button.grid(row=5, column=4, padx=2, pady=2)

#Subtract Button
Subtract_Button = Button(input_frame, text="-", bg='darkgray', fg='black', command=lambda: FORMULA.set(FORMULA.get() + "-"))
Subtract_Button.grid(row=6, column=4, padx=2, pady=2)

#Multiply Button
Multiply_Button = Button(input_frame, text="*", bg='darkgray', fg='black', command=lambda: FORMULA.set(FORMULA.get() + "*"))
Multiply_Button.grid(row=4, column=4, padx=2, pady=2)

#Divide Button
Divide_Button = Button(input_frame, text="/", bg='darkgray', fg='black', command=lambda: FORMULA.set(FORMULA.get() + "/"))
Divide_Button.grid(row=7, column=4, padx=2, pady=2)

#Calculate Button
Calculate_Button = Button(input_frame, text="=", bg='darkgray', fg='black',command=calculate_result)
Calculate_Button.grid(row=7, column=5, padx=2, pady=2)

window.mainloop()