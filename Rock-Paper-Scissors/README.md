# Rock, Paper, Scissors

This folder contains two Rock, Paper, Scissors programs written in Python: **simple_rock_paper_scissors.py** and a modular version split across **rock_paper_scissors_module.py** and **rock_paper_scissors_main.py**. Both programs simulate a classic Rock, Paper, Scissors game where the player competes against the computer in a best-of-three match.

---

## Simple Rock, Paper, Scissors

The **Simple Rock, Paper, Scissors** (`simple_rock_paper_scissors.py`) is a self-contained, beginner-friendly version of the game. Players can:

- Choose rock, paper, or scissors each round (full word or single-letter shortcuts)
- Compete against a computer opponent
- Track scores by round until one player reaches 2 wins
- Replay the game or exit after each match

This program demonstrates loops, conditional logic, randomization, functions, and user input handling.

![Simple RPS Screenshot/GIF](../_media/simplerps.gif)

---

## Modular Rock, Paper, Scissors

The **Modular Rock, Paper, Scissors** version splits the game into two files to demonstrate Python's module system:

- **`rock_paper_scissors_module.py`**: Contains all game logic: `userGuess()`, `compGuess()`, `whoWon()`, and `NewRound()`, along with shared game state variables (`Round`, `PlayerWins`, `ComputerWins`)
- **`rock_paper_scissors_main.py`**: Imports the module and runs the main game loop, handling score updates, win detection, and round progression

This version demonstrates the same core gameplay as the simple version but showcases concepts such as modular design, importing and using custom modules, separating concerns between logic and execution, and global state management across files.

![Modular RPS Screenshot/GIF](../_media/modularrps.gif)

---

## Future Plans

- **GUI Interface:** Use Tkinter to build a graphical version with clickable buttons
- **Best-of-N Mode:** Let players choose the number of wins required before starting
- **Score Persistence:** Track win/loss history across multiple sessions

---

## Requirements

Before running the programs, ensure the following:

1. **Python 3.x** is installed.
2. The built-in **`random`** module is used, so no additional installs required.

For instructions on installing Python and libraries, see [Python Installation Guide](../README.md#installing-python).

---

## Usage
In a **coding editor/environment** (e.g., VS Code, PyCharm) or directly from the command line:
- **Windows:** Command Prompt or PowerShell
- **macOS / Linux:** Terminal

### Steps:
1. **Navigate to the project folder:**
   ```bash
   cd mini-projects/Rock-Paper-Scissors
   ```
2. **Run the program:**
- **Windows:**
    ```bash
    python simple_rock_paper_scissors.py
    ```
    or
    ```bash
    python rock_paper_scissors_main.py
    ```
- **macOS / Linux:**
    ```bash
    python3 simple_rock_paper_scissors.py
    ```
    or
    ```bash
    python3 rock_paper_scissors_main.py
    ```

> **Note:** When running the modular version (`rock_paper_scissors_main.py`), both `rock_paper_scissors_main.py` and `rock_paper_scissors_module.py` must be in the same folder.