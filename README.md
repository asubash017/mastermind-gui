# Mastermind Game (Python GUI)

A simple **Mastermind game** implemented in Python using **Tkinter**.  
The game allows the player to guess a secret code made of colors and provides feedback for each guess. Previous guesses are displayed so the player can track their progress.

---

## Features

- Randomly generates a secret code of 4 colors.
- Player has 10 tries to guess the code.
- Gives feedback for each guess:
  - Number of colors in the correct position.
  - Number of correct colors in the wrong position.
- Shows **guess history** to track previous attempts.
- User-friendly **GUI interface** using Tkinter.

---

## Installation

1. Clone the repository:

```bash
git clone https://github.com/asubash017/mastermind-gui.git
cd mastermind-gui
pip install -r requirements.txt
python main.py
