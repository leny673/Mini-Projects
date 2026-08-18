# Random Fun

This folder contains two beginner-friendly Python programs: **guess_num.py** and **mad_libs.py**. Both programs are designed to be fun, interactive experiences that demonstrate core Python concepts like loops, conditionals, user input handling, and string formatting.

---

## Number Guessing Game

The **Number Guessing Game** (`guess_num.py`) challenges the user to guess a random number between 1 and 10. The user has **3 chances** to guess correctly, with hints provided after each incorrect guess.

Key features:
- Random number generation using Python's `random` module
- Lives system using a heart display that decrements with each incorrect guess
- Hints that tell the user whether their guess is too high or too low
- Feedback at the end of the game

This program demonstrates the use of `while` loops, conditional branching, and the importance of loop conditions; specifically, using `chancesToGuess > 0` to ensure the loop only runs while valid tries remain.

![Number Guessing Game Screenshot/GIF](../_media/guessnum.gif)

---

## Mad Libs

The **Mad Libs** program (`mad_libs.py`) prompts the user to enter a series of words (adjectives, verbs, nouns, etc.) that are then inserted into a story template to create a humorous, randomized result.

Key features:
- Collects multiple types of user input
- Uses Python's `str.format()` method to insert user inputs into the story template
- Produces a complete, personalized story printed to the console

This program demonstrates string formatting, variable handling, and basic user input collection.

![Mad Libs Screenshot/GIF](../_media/madlibs.gif)

---

## Future Plans

- **Score Tracking:** Keep a running record of wins and losses across multiple rounds of the guessing game
- **Difficulty Levels:** Allow the user to choose a range (e.g., 1–10, 1–50, 1–100) and adjust the number of chances accordingly
- **Multiple Mad Libs Templates:** Let the user choose from several different story templates
- **Input Validation:** Add error handling to ensure the user enters the expected type of word for each Mad Libs prompt

---

## Requirements

Before running the programs, ensure the following:

1. **Python 3.x** is installed.

For instructions on installing Python and libraries, see [Python Installation Guide](../README.md#installing-python).

---

## Usage
In a **coding editor/environment** (e.g., VS Code, PyCharm) or directly from the command line:
- **Windows:** Command Prompt or PowerShell
- **macOS / Linux:** Terminal

### Steps:
1. **Navigate to the project folder:**
   ```bash
   cd mini-projects/RandomFun
   ```
2. **Run the program:**
- **Windows:**
    ```bash
    python guess_num.py
    ```
    or
    ```bash
    python mad_libs.py
    ```
- **macOS:**
    ```bash
    python3 guess_num.py
    ```
    or
    ```bash
    python3 mad_libs.py
    ```