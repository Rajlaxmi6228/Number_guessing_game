
import tkinter as tk
import random

# Main window
root = tk.Tk()
root.title("Number Guessing Game")
root.geometry("500x600")
root.configure(bg="#101827")
root.resizable(False, False)

# Generate random number
list = []

for elements in range(1, 101):
    list.append(elements)

computer = random.choice(list)

# Chances counter
i = 0

# Game title
title = tk.Label(
    root,
    text="NUMBER GUESSING GAME",
    font=("Arial", 22, "bold"),
    bg="#101827",
    fg="#22D3EE"
)
title.pack(pady=30)

# Instructions
instructions = tk.Label(
    root,
    text="Guess a number between 1 and 100",
    font=("Arial", 13),
    bg="#101827",
    fg="white"
)
instructions.pack(pady=10)

# Chances information
chances = tk.Label(
    root,
    text="You have 10 chances!",
    font=("Arial", 14, "bold"),
    bg="#101827",
    fg="#A3E635"
)
chances.pack(pady=20)

# Input field
guess_entry = tk.Entry(
    root,
    font=("Arial", 18, "bold"),
    justify="center",
    width=12,
    bg="#1E293B",
    fg="#22D3EE",
    insertbackground="white",
    relief="flat"
)
guess_entry.pack(pady=15)



def check_guess():
    global i

    # Get input
    user_input = guess_entry.get().strip()

    # Check empty input
    if user_input == "":
        result.config(text="Please enter a number!",
                      fg="#F472B6")
        return

    # Check whether input is a number
    if not user_input.isdigit():
        result.config(text="Only numbers are allowed!",
                      fg="#F472B6")
        return

    global you
    you = int(user_input)

    # Check number range
    if you < 1 or you > 100:
        result.config(text="Enter a number between 1 and 100!",
                      fg="#F472B6")
        return

    # Enable Guess button
    guess_button.config(state="normal")

    # Original game logic
    i = i + 1

    if you < computer:
        result.config(text="Guess something greater!!",
                      fg="#22D3EE")

    elif you > computer:
        result.config(text="Guess something smaller!!",
                      fg="#F472B6")

    else:
        result.config(text="You did it!! 🎉",
                      fg="#A3E635")
        guess_button.config(state="disabled")

    chances.config(text=f"Chances remaining: {10-i}")

    if you == computer:
        chances.config(text=f"You won in {i} attempts!")

    elif i == 10:
        result.config(text=f"Game Over! Number was {computer}",
                      fg="#F472B6")
        guess_button.config(state="disabled")
        guess_button.config(state="normal")


def restart_game():
    global computer, i

    # Generate a new number
    computer = random.choice(list)

    # Reset chances
    i = 0

    # Clear input
    guess_entry.delete(0, tk.END)

    # Reset messages
    result.config(
        text="Enter your guess!",
        fg="#F472B6"
    )

    chances.config(
        text="You have 10 chances!",
        fg="#A3E635"
    )

    # Enable Guess button
    guess_button.config(state="normal")

    # Focus on input field
    guess_entry.focus()

# Guess button
guess_button = tk.Button(
    root,
    text="GUESS",
    font=("Arial", 14, "bold"),
    bg="#A3E635",
    fg="#101827",
    width=15,
    command=check_guess
)
guess_button.pack(pady=15)
root.bind("<Return>", lambda event: check_guess())

# Result message
result = tk.Label(
    root,
    text="Enter your guess!",
    font=("Arial", 14, "bold"),
    bg="#101827",
    fg="#F472B6"
)
result.pack(pady=20)

# Restart button
restart_button = tk.Button(
    root,
    text="RESTART GAME",
    font=("Arial", 12, "bold"),
    bg="#F472B6",
    fg="#101827",
    width=15,
    command=restart_game
)
restart_button.pack(pady=15)

footer = tk.Label(
    root,
    text="GOOD LUCK, PLAYER!",
    font=("Arial", 10, "bold"),
    bg="#101827",
    fg="#22D3EE"
)
footer.pack(side="bottom", pady=15)

root.mainloop()
