import tkinter as tk
import random
import string

def generate_password():
    try:
        length = int(entry_length.get())
        if length < 8:
            raise ValueError("Password length should be at least 8 characters.")
        
        all_chars = string.ascii_letters + string.digits + string.punctuation
        password = ''.join(random.choice(all_chars) for _ in range(length))
        output_var.set(password)
    except ValueError as e:
        output_var.set(f"Error: {e}")

def copy_to_clipboard():
    password = output_var.get()
    if password:
        try:
            root.clipboard_clear()
            root.clipboard_append(password)
            root.update()  # Ensure the clipboard is updated
            output_var.set("Password copied to clipboard!")
        except Exception as e:
            output_var.set(f"Could not copy to clipboard: {e}")
    else:
        output_var.set("No password to copy.")

# Create the main window
root = tk.Tk()
root.title("Random Password Generator")
root.geometry("400x300")

# Create and place widgets
tk.Label(root, text="Enter password length:").pack(pady=5)

entry_length = tk.Entry(root)
entry_length.pack(pady=5)

output_var = tk.StringVar()
tk.Entry(root, textvariable=output_var, width=40).pack(pady=5)

tk.Button(root, text="Generate Password", command=generate_password).pack(pady=10)
tk.Button(root, text="Copy to Clipboard", command=copy_to_clipboard).pack(pady=5)

root.mainloop()
