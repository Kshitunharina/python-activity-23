from tkinter import *
import random
import time

# Initialize the main window
root = Tk()
root.title("Restaurant Management System")
root.geometry("700x400")

# Display current time
localtime = time.asctime(time.localtime(time.time()))

# Header Labels
Label(root, font=('Arial', 15, 'bold'), text="Restaurant Billing System", fg="#003166", bd=10).place(x=150, y=0)
Label(root, font=('Arial', 10), text=localtime, fg="#003166").place(x=250, y=40)

# Order Number Generator
def generate_order_number():
    order_number.delete(0, END)
    order_number.insert(END, str(random.randint(1000, 9999)))

Label(root, text="Order Number").place(x=200, y=70)
order_number = Entry(root)
order_number.place(x=310, y=70)
Button(root, text="New Order", bg="#8cd3ff", width=10, command=generate_order_number).place(x=100, y=65)

# Menu Items and Quantities
menu_items = ["Pizza", "Burger", "Pasta", "Salad", "Soda"]
item_vars = {item: IntVar() for item in menu_items}

Label(root, text="Select Items and Quantity").place(x=50, y=100)
for i, item in enumerate(menu_items, start=1):
    Label(root, text=item).place(x=50, y=100 + i*30)
    Entry(root, textvariable=item_vars[item]).place(x=150, y=100 + i*30)

# Price Calculation
def calculate_total():
    prices = {"Pizza": 200, "Burger": 100, "Pasta": 150, "Salad": 80, "Soda": 50}
    subtotal = sum(item_vars[item].get() * prices[item] for item in menu_items)
    tax = subtotal * 0.05
    service_charge = subtotal * 0.10
    total = subtotal + tax + service_charge
    subtotal_var.set(f"₹ {subtotal}")
    tax_var.set(f"₹ {tax}")
    service_charge_var.set(f"₹ {service_charge}")
    total_var.set(f"₹ {total}")

# Display Calculations
Label(root, text="Subtotal").place(x=50, y=300)
Label(root, text="Tax (5%)").place(x=50, y=330)
Label(root, text="Service Charge (10%)").place(x=50, y=360)
Label(root, text="Total").place(x=50, y=390)

subtotal_var = StringVar()
tax_var = StringVar()
service_charge_var = StringVar()
total_var = StringVar()

Label(root, textvariable=subtotal_var).place(x=200, y=300)
Label(root, textvariable=tax_var).place(x=200, y=330)
Label(root, textvariable=service_charge_var).place(x=200, y=360)
Label(root, textvariable=total_var).place(x=200, y=390)

Button(root, text="Calculate Total", bg="#8cd3ff", width=15, command=calculate_total).place(x=100, y=420)

root.mainloop()
