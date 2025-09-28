import random
import tkinter as tk
from tkinter import messagebox

COLOR = ["R", "G", "B", "Y", "W", "O"]
TRIES = 10
CODE_LENGTH = 4

# --- Game Logic Functions ---
def generate_code():
    return [random.choice(COLOR) for _ in range(CODE_LENGTH)]

def check_code(guess, real_code):
    color_counts = {}
    correct_pos = 0
    incorrect_pos = 0

    for color in real_code:
        color_counts[color] = color_counts.get(color, 0) + 1

    for guess_color, real_color in zip(guess, real_code):
        if guess_color == real_color:
            correct_pos += 1
            color_counts[guess_color] -= 1

    for guess_color, real_color in zip(guess, real_code):
        if guess_color != real_color and color_counts.get(guess_color, 0) > 0:
            incorrect_pos += 1
            color_counts[guess_color] -= 1

    return correct_pos, incorrect_pos

# --- GUI Functions ---
def submit_guess():
    global tries_left
    guess_text = guess_entry.get().upper().split()
    
    if len(guess_text) != CODE_LENGTH:
        messagebox.showwarning("Input Error", f"Enter exactly {CODE_LENGTH} colors!")
        return

    for color in guess_text:
        if color not in COLOR:
            messagebox.showwarning("Input Error", f"Invalid color: {color}")
            return

    tries_left -= 1
    correct, incorrect = check_code(guess_text, secret_code)
    
    # Update guess history
    history_text = f"Guess: {' '.join(guess_text)} | Correct: {correct} | Wrong Position: {incorrect}\n"
    history_label.config(text=history_label.cget("text") + history_text)

    # Update tries left
    feedback_label.config(text=f"Tries Left: {tries_left}")

    if correct == CODE_LENGTH:
        messagebox.showinfo("You Won!", "Congratulations! You guessed the code!")
        root.destroy()
    elif tries_left == 0:
        messagebox.showinfo("Game Over", f"You ran out of tries. Code was: {' '.join(secret_code)}")
        root.destroy()

# --- Initialize Game ---
secret_code = generate_code()
tries_left = TRIES

# --- GUI Setup ---
root = tk.Tk()
root.title("Mastermind Game")
root.geometry("500x300")

tk.Label(root, text=f"Enter your guess ({CODE_LENGTH} colors from {', '.join(COLOR)}):").pack(pady=5)
guess_entry = tk.Entry(root, width=30)
guess_entry.pack(pady=5)

tk.Button(root, text="Submit Guess", command=submit_guess).pack(pady=5)

feedback_label = tk.Label(root, text=f"Tries Left: {TRIES}", fg="blue")
feedback_label.pack(pady=5)

tk.Label(root, text="Guess History:").pack(pady=(10,0))
history_label = tk.Label(root, text="", justify="left", anchor="w")
history_label.pack(pady=5)

root.mainloop()
