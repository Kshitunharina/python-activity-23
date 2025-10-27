from tkinter import *
from tkinter import messagebox

# Create the main window
root = Tk()
root.title('Multiply Two Numbers')
root.geometry('400x300')

# Add a label at the top
lbl = Label(root, text="Let's Multiply Two Numbers", fg="white", bg="#072F5F", height=2, width=300)
lbl.pack()

# Add labels and entry widgets for user input
n1_lbl = Label(root, text="Enter Number 1", bg="#3895D3")
n1_lbl.pack()
n1_entry = Entry(root)
n1_entry.pack()

n2_lbl = Label(root, text="Enter Number 2", bg="#3895D3")
n2_lbl.pack()
n2_entry = Entry(root)
n2_entry.pack()

# Function to calculate the product
def multiply():
    try:
        # Fetch the numbers from entry widgets
        n1 = float(n1_entry.get())
        n2 = float(n2_entry.get())
        product = n1 * n2

        # Display the result in a message box
        messagebox.showinfo("Result", f"The product is: {product}")
    except ValueError:
        # Handle invalid input
        messagebox.showerror("Input Error", "Please enter valid numbers.")

# Add a button to trigger the multiplication
btn = Button(root, text="Calculate", command=multiply, height=2, bg="#1261A0", fg='white')
btn.pack()

# Start the Tkinter event loop
root.mainloop()
