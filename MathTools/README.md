# Math Tools

This folder contains two math utility programs written in Python: **slope_calculator.py** and **temp_converter.py**. Both programs are designed to help users perform common mathematical and scientific calculations through a simple console interface.

---

## Slope Calculator

The **Slope Calculator** (`slope_calculator.py`) is a straightforward tool that calculates the slope of a line given two coordinate points. Users can:

- Input two points on a coordinate plane (x1, y1) and (x2, y2)
- Calculate the slope using the rise-over-run formula: **(y2 − y1) / (x2 − x1)**
- View the result expressed both as a fraction and a decimal

This program demonstrates concepts such as user input handling, type conversion, and formatted string output.

![Slope Calculator Screenshot/GIF](../_media/slopecalc.gif)

---

## Temperature Converter

The **Temperature Converter** (`temp_converter.py`) is a universal conversion tool that supports all combinations of the three most common temperature scales. Users can:

- Convert between **Celsius (°C)**, **Fahrenheit (°F)**, and **Kelvin (K)**
- Choose from **6 conversion options** via a numbered menu
- Receive accurate, rounded results instantly

This program demonstrates concepts such as conditional logic, arithmetic formulas, and basic menu-driven design.

![Temperature Converter Screenshot/GIF](../_media/tempconverter.gif)

---

## Future Plans

- **Input Validation:** Handle invalid or out of range inputs (e.g., temperatures below absolute zero)
- **Loop Support:** Allow users to perform multiple calculations without restarting
- **Expanded Math Tools:** Add additional calculators such as quadratic formula, unit converter, or statistics tools
- **GUI Interface:** Use Tkinter to build a graphical version of both tools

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
   cd mini-projects/MathTools
   ```
2. **Run the program:**
- **Windows:**
    ```bash
    python slope_calculator.py
    ```
    or
    ```bash
    python temp_converter.py
    ```
- **macOS:**
    ```bash
    python3 slope_calculator.py
    ```
    or
    ```bash
    python3 temp_converter.py
    ```