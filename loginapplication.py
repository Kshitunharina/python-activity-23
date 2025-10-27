from tkinter import *
from tkinter import messagebox

# Function to validate login
def validate_login():
    username = username_entry.get()
    password = password_entry.get()
    
    # Simple validation (you can replace this with a database check)
    if username == "admin" and password == "password123":
        messagebox.showinfo("Login Successful", "Welcome, Admin!")
    else:
        messagebox.showerror("Login Failed", "Invalid username or password")

# Create the main window
root = Tk()
root.title("Login Form")
root.geometry("300x200")

# Create and place the username label and entry
username_label = Label(root, text="Username:")
username_label.grid(row=0, column=0, padx=10, pady=10, sticky=W)
username_entry = Entry(root)
username_entry.grid(row=0, column=1, padx=10, pady=10)

# Create and place the password label and entry
password_label = Label(root, text="Password:")
password_label.grid(row=1, column=0, padx=10, pady=10, sticky=W)
password_entry = Entry(root, show="*")
password_entry.grid(row=1, column=1, padx=10, pady=10)

# Create and place the login button
login_button = Button(root, text="Login", command=validate_login)
login_button.grid(row=2, column=0, columnspan=2, pady=20)

# Start the Tkinter event loop
root.mainloop()
