from tkinter import *
from datetime import date

# Create Window
window = Tk()

# Set the window Title and Geometry
window.title('Getting started with widgets')
window.geometry('400x300')

# Widgets
label_prompt = Label(window, text="Enter your name:")
label_prompt.pack(pady=10)

entry_name = Entry(window, width=30)
entry_name.pack(pady=5)

text_box = Text(window, height=4, width=35)
text_box.pack(pady=10)

def greet():
    name = entry_name.get().strip()
    today = date.today().strftime("%B %d, %Y")
    if name:
        greeting = f"Hello, {name}! Today is {today}."
    else:
        greeting = "Please enter your name."
    # Clear text box and insert greeting
    text_box.delete('1.0', END)
    text_box.insert(END, greeting)

btn_greet = Button(window, text="Greet Me", command=greet)
btn_greet.pack(pady=5)

# Start the GUI event loop
window.mainloop()
