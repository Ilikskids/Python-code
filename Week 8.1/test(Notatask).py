from tkinter import *
import random
root = Tk()
root.geometry('500x350')
correct_number= random.randint(1,10)
my_label= Label(root, text="Guess a number from 1 to 10", font=("Times New Roman", 24))
my_label.pack()
entry = Entry(root)
entry.pack()

result = Label(root, text="")
result.pack()

def check_guess():
    guess = int(entry.get())
    
    if guess == correct_number:
        result.config(text="Correct")
    else:
        result.config(text="Wrong")
def show_answer():
    result.config(text=f"The correct number is {correct_number}")
Button(root, text="Submit", command=check_guess).pack()
Button(root, text="Show Answer", command=show_answer).pack()
root.mainloop()