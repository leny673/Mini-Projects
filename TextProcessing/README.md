# Text Processing

This folder contains three text analysis programs written in Python: **email_extractor.py**, **lincoln_vs_swift.py**, and **text_sophistication.py**. Each program demonstrates a different approach to processing and analyzing text data using string manipulation, custom algorithms, and function design.

---

## Email Extractor

The **Email Extractor** (`email_extractor.py`) scans through blocks of text and extracts all email addresses found within them. Features include:

- Extracting all email addresses from a string of text
- Removing duplicate emails to return a unique list
- Cleaning incorrect or partially surrounded emails (e.g., wrapped in brackets or parentheses)
- Searching whether a specific email exists within a given list

This program demonstrates string parsing and list manipulation.

![Email Extractor Screenshot/GIF](../_media/emailextractor.gif)

---

## Lincoln vs. Swift

The **Lincoln vs. Swift** analysis (`lincoln_vs_swift.py`) compares the writing styles of Abraham Lincoln's *Second Inaugural Address* and Taylor Swift's *Anti-Hero* by running text metrics on both. Features include:

- Cleaning raw text by stripping punctuation and extra whitespace
- Counting total characters, total words, and unique words
- Identifying words longer than 7 characters
- Calculating average word length across both texts

This program highlights how text cleaning choices can impact analysis output. A different cleaning process can produce entirely different results.

![Lincoln vs. Swift Screenshot/GIF](../_media/lincolnvsswift.jpg)

---

## Text Sophistication Algorithm

The **Text Sophistication Algorithm** (`text_sophistication.py`) assigns a "smart score" to a piece of text based on several factors. Three sample texts are analyzed at different reading levels: **4th Grade**, **10th Grade**, and **Ph.D.** Features include:

- Counting total characters, words, unique words, and long words (7+ characters)
- Tracking punctuation usage, with extra weight given to complex marks like semicolons (`;`), colons (`:`), em dashes (`—`), and hyphens (`-`)
- Calculating average word variety and average word length
- Producing a weighted overall "smart score" combining all factors

This program explores how to weigh writing complexity through a custom scoring system and demonstrates the challenge of balancing weighted factors to produce a meaningful result.

![Text Sophistication Screenshot/GIF](../_media/textsophistication.jpg)

---

## Future Plans

- **File Input Support:** Allow users to load any `.txt` file for analysis rather than hardcoded strings
- **Visualization:** Display word frequency and score breakdowns as bar charts using `matplotlib`
- **Email Validator:** Add regex-based validation to improve email extraction accuracy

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
    cd mini-projects/TextProcessing
    ```
2. **Run a program:**
- **Windows:**
    ```bash
    python email_extractor.py
    ```
    ```bash
    python lincoln_vs_swift.py
    ```
    ```bash
    python text_sophistication.py
    ```
- **macOS / Linux:**
    ```bash
    python3 email_extractor.py
    ```
    ```bash
    python3 lincoln_vs_swift.py
    ```
    ```bash
    python3 text_sophistication.py
    ```