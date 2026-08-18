# ATM Machine

This folder contains two ATM simulation programs written in Python: **simple_atm_machine.py** and **adv_atm_machine.py**. Both programs are designed to simulate the functionality of an ATM, allowing users to perform banking transactions in a console environment.

---

## Simple ATM Machine 

The **Simple ATM Machine** (`simple_atm_machine.py`) is a beginner-friendly ATM simulation designed for basic banking operations. Users can:  

- Check savings and checking account balances  
- Withdraw and deposit funds  
- Perform multiple transactions in a session  

This program contains loops, conditional statements, and user input handling.

![Simple ATM Screenshot/GIF](../_media/simpleatm.gif)

---

## Advanced ATM Machine

The **Advanced ATM Machine** (`adv_atm_machine.py`) builds upon the simple version and includes more improved features such as:

- Multiple account support (e.g., checking, savings)  
- Deposit, withdrawal, check writing (for checking accounts), and fund transfers  
- Input validation and error handling  

This program demonstrates concepts such as classes, inheritance, modular design, and structured error handling.

![Advanced ATM Screenshot/GIF](../_media/advatm.gif)

---

## Future Plans

- **GUI Interface:** Use Tkinter to create a graphical version of the ATM  
- **PIN Verification:** Add authentication for account security  
- **Integration with Database:** Store account data for persistence  
- **Transaction Logging:** Maintain a log of transactions for each account  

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
   cd mini-projects/ATMMachine
2. **Run the program:**
- **Windows:**  
    ```bash
    python simple_atm_machine.py
    ```
    or
    ```bash
    python adv_atm_machine.py
- **macOS:**  
    ```bash
    python3 simple_atm_machine.py
    ```
    or
    ```bash
    python3 adv_atm_machine.py