# PetBytes

This folder contains two virtual pet simulation programs written in Python: **simple_pet_bytes.py** and **pet_bytes.py**. Both programs let users adopt and care for virtual pets by feeding them and playing with them within a console environment.

---

## E-Pet

The **E-Pet** (`simple_pet_bytes.py`) is a beginner-friendly virtual pet simulation that introduces object-oriented programming through a single, flexible pet class. Users can:

- Adopt a pet with a randomly assigned type and greeting
- Feed and play with their pets to keep them happy
- Monitor hunger and boredom levels that change over time
- Manage multiple pets across a single session

This program demonstrates the use of classes, instance variables, dictionaries, randomness, and input validation with error handling.

![E-Pet Screenshot/GIF](../_media/epet.gif)

---

## PetBytes Evolution

The **PetBytes Evolution** (`pet_bytes.py`) builds upon the simple version using class inheritance to give each pet type a unique identity. Features include:

- Four adoptable pet types: Fish, Dog, Cat, and Bird
- Unique `playPet()` interactions for each pet type
- Shared behavior inherited from a base `clPet` parent class
- A `__str__` method in each subclass for clean, readable pet info display
- Input validation and error handling throughout

This program demonstrates inheritance, method overriding, subclass design, and the consistent use of `self` within class methods.

![PetBytes Evolution Screenshot/GIF](../_media/petbytes.gif)

---

## Concepts Covered

- **Object-Oriented Programming**: Designing classes that encapsulate both properties (instance variables) and behaviors (methods)
- **Inheritance**: Subclasses (`clPetFish`, `clPetDog`, `clPetCat`, `clPetBird`) inheriting from a shared `clPet` parent class
- **Method Overriding**: Each subclass defines its own `playPet()` and `__str__()` to reflect unique behavior
- **Instance Variables**: Managing object state with `self.strPetName`, `self.intHunger`, and `self.intBoredom`
- **Dictionaries & Randomness**: Using `random.choice(list(dPetTypes.items()))` to randomly select a pet type with its assigned greeting from a dictionary
- **Error Handling**: `try-except` blocks to catch `ValueError` and `IndexError` for invalid user inputs

---

## Future Plans

- **GUI Interface:** Build a graphical version using Tkinter with pet sprites and animated status bars
- **Pet Evolution System:** Allow pets to level up or evolve based on how well they are cared for
- **Save & Load:** Persist pet data between sessions using file I/O or a database
- **Expanded Pet Roster:** Add more animal types with distinct behaviors and traits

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
   cd mini-projects/PetBytes
   ```
2. **Run the program:**
- **Windows:**
    ```bash
    python simple_pet_bytes.py
    ```
    or
    ```bash
    python pet_bytes.py
    ```
- **macOS / Linux:**
    ```bash
    python3 simple_pet_bytes.py
    ```
    or
    ```bash
    python3 pet_bytes.py
    ```