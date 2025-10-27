from tkinter import *
import datetime
from tkinter import messagebox

# Create the main window
root = Tk()
root.title('Age Calculator App')
root.geometry('400x400')

# Create a frame to organize elements better
frame = Frame(master=root, height=200, width=360, bg="#FAB072")
frame.place(x=20, y=0)

# Add widgets
lbl1 = Label(frame, text="Name", bg="#CA3433", fg='white', width=12)
lbl2 = Label(frame, text="Year", bg="#CA3433", fg='white', width=12)
lbl3 = Label(frame, text="Month", bg="#CA3433", fg='white', width=12)
lbl4 = Label(frame, text="Date", bg="#CA3433", fg='white', width=12)

name_entry = Entry(frame)
year_entry = Entry(frame)
month_entry = Entry(frame)
date_entry = Entry(frame)

lbl1.pack(pady=5)
name_entry.pack(pady=5)
lbl2.pack(pady=5)
year_entry.pack(pady=5)
lbl3.pack(pady=5)
month_entry.pack(pady=5)
lbl4.pack(pady=5)
date_entry.pack(pady=5)

def calculate():
    try:
        name = name_entry.get()
        year = int(year_entry.get())
        month = int(month_entry.get())
        day = int(date_entry.get())
        
        today = datetime.date.today()
        birth_date = datetime.date(year, month, day)
        
        age_years = today.year - birth_date.year
        age_months = today.month - birth_date.month
        age_days = today.day - birth_date.day
        
        if age_months < 0:
            age_months += 12
            age_years -= 1
        if age_days < 0:
            age_days += 30
            age_months -= 1
        
        result = f"Hello {name}, you are {age_years} years, {age_months} months, and {age_days} days old."
        messagebox.showinfo("Age Calculation Result", result)
    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid numbers for year, month, and date.")

btn = Button(root, text="Calculate Age", command=calculate, bg="red")
btn.pack(pady=20)

root.mainloop()
