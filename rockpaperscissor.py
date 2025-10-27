import tkinter as tk
import random

def play_game(user_choice):
    choices = ["Rock", "Paper", "Scissors"]
    computer_choice = random.choice(choices)
    
    if user_choice == computer_choice:
        result = "It's a tie!"
    elif (user_choice == "Rock" and computer_choice == "Scissors") or \
         (user_choice == "Paper" and computer_choice == "Rock") or \
         (user_choice == "Scissors" and computer_choice == "Paper"):
        result = f"You win! Computer chose {computer_choice}."
    else:
        result = f"You lose! Computer chose {computer_choice}."
    
    result_label.config(text=result)

# Create the main window
root = tk.Tk()
root.title("Rock Paper Scissors Game")

# Create buttons for user choices
rock_button = tk.Button(root, text="Rock", width=20, command=lambda: play_game("Rock"))
rock_button.pack(pady=10)

paper_button = tk.Button(root, text="Paper", width=20, command=lambda: play_game("Paper"))
paper_button.pack(pady=10)

scissors_button = tk.Button(root, text="Scissors", width=20, command=lambda: play_game("Scissors"))
scissors_button.pack(pady=10)

# Label to display the result
result_label = tk.Label(root, text="", font=("Arial", 14))
result_label.pack(pady=20)

# Start the Tkinter event loop
root.mainloop()
