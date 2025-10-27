import tkinter as tk
from tkinter import messagebox

def submit_form():
    name = name_entry.get()
    street = street_entry.get()
    city = city_entry.get()
    state = state_entry.get()
    zip_code = zip_entry.get()
    country = country_entry.get()

    if not all([name, street, city, state, zip_code, country]):
        messagebox.showerror("Input Error", "All fields are required.")
        return

    # Here, you can process the data as needed (e.g., save to a file or database)
    print(f"Name: {name}")
    print(f"Street: {street}")
    print(f"City: {city}")
    print(f"State: {state}")
    print(f"ZIP Code: {zip_code}")
    print(f"Country: {country}")

    messagebox.showinfo("Success", "Address submitted successfully!")

def clear_form():
    name_entry.delete(0, tk.END)
    street_entry.delete(0, tk.END)
    city_entry.delete(0, tk.END)
    state_entry.delete(0, tk.END)
    zip_entry.delete(0, tk.END)
    country_entry.delete(0, tk.END)

# Create the main window
root = tk.Tk()
root.title("Address Entry Form")
root.geometry("400x400")

# Create and place labels and entry widgets
tk.Label(root, text="Full Name:").pack(pady=5)
name_entry = tk.Entry(root, width=50)
name_entry.pack(pady=5)

tk.Label(root, text="Street Address:").pack(pady=5)
street_entry = tk.Entry(root, width=50)
street_entry.pack(pady=5)

tk.Label(root, text="City:").pack(pady=5)
city_entry = tk.Entry(root, width=50)
city_entry.pack(pady=5)

tk.Label(root, text="State/Province:").pack(pady=5)
state_entry = tk.Entry(root, width=50)
state_entry.pack(pady=5)

tk.Label(root, text="ZIP/Postal Code:").pack(pady=5)
zip_entry = tk.Entry(root, width=50)
zip_entry.pack(pady=5)

tk.Label(root, text="Country:").pack(pady=5)
country_entry = tk.Entry(root, width=50)
country_entry.pack(pady=5)

# Create and place buttons
submit_button = tk.Button(root, text="Submit", command=submit_form)
submit_button.pack(pady=10)

clear_button = tk.Button(root, text="Clear", command=clear_form)
clear_button.pack(pady=10)

# Start the Tkinter event loop
root.mainloop()
