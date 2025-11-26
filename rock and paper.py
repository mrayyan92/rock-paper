import tkinter as tk
import random

def play(user_choice):
    choices = ["rock", "paper", "scissors"]
    computer_choice = random.choice(choices)

    user_label.config(text=f"You chose: {user_choice}")
    computer_label.config(text=f"Computer chose: {computer_choice}")

    if user_choice == computer_choice:
        result = "It's a Tie!"
    elif (user_choice == "rock" and computer_choice == "scissors") or \
         (user_choice == "paper" and computer_choice == "rock") or \
         (user_choice == "scissors" and computer_choice == "paper"):
        result = "You Win!"
    else:
        result = "Computer Wins!"

    result_label.config(text=result)

root = tk.Tk()
root.title("Rock Paper Scissors")
root.geometry("350x300")
root.resizable(False, False)

title_label = tk.Label(root, text="Rock Paper Scissors", font=("Arial", 18, "bold"))
title_label.pack(pady=10)

user_label = tk.Label(root, text="You chose: ", font=("Arial", 12))
user_label.pack()

computer_label = tk.Label(root, text="Computer chose: ", font=("Arial", 12))
computer_label.pack()

result_label = tk.Label(root, text="", font=("Arial", 16, "bold"), fg="blue")
result_label.pack(pady=15)

button_frame = tk.Frame(root)
button_frame.pack(pady=10)

rock_btn = tk.Button(button_frame, text="Rock", width=10, command=lambda: play("rock"))
paper_btn = tk.Button(button_frame, text="Paper", width=10, command=lambda: play("paper"))
scissors_btn = tk.Button(button_frame, text="Scissors", width=10, command=lambda: play("scissors"))

rock_btn.grid(row=0, column=0, padx=5)
paper_btn.grid(row=0, column=1, padx=5)
scissors_btn.grid(row=0, column=2, padx=5)

root.mainloop()