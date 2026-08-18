# Employee Database

This folder contains three versions of an **Employee Database program**, each progressively more advanced. All versions allow you to manage employees by **adding**, **removing**, and **viewing** employee records. This project demonstrates how programs evolve, in this case, from simple dictionaries to full file persistence with error-handling.

---

## Simple Employee Database

The **Simple Employee Database** (`simple_employee_database.py`) is beginner-friendly that uses functions, loops, basic input handling (no error-handling yet), and a **nested dictionary** to store employee details such as:  

- Name  
- Age  
- Salary  
- Job Title  

![Simple Employee DB Screenshot/GIF](../_media/simpleempdb.gif)

---

## Employee Database

The **Employee Database** (`employee_database.py`) is a more robust and improved version of the [Simple Employee Database](#simple-employee-database). It demonstrates two important Python programming philosophies for writing safer, reliable code:

### **LBYL — Look Before You Leap**  
Validate inputs and conditions *before* performing an operation.  
Example: checking that the age input contains only numbers **before** converting it to an integer.

### **EAFP — Easier to Ask Forgiveness Than Permission**  
Attempt an action first and handle exceptions only if something goes wrong.  
Example: using `try`/`except` to safely process salary inputs and catch invalid formats.

### Improvements in this version:
- Stronger input validation  
- Better program stability  
- Cleaner user interaction  
- Prevents crashes due to invalid data  

![Employee DB Screenshot/GIF](../_media/empdatabase.gif)

---

## Advanced Employee Database

**Advanced Employee Database** (`adv_employee_db.py`) introduces **saving and loading employee data** for employee data using Python’s built-in `pickle` module. This version expands on the [Employee Database](#employee-database) by implementing file I/O, object serialization, and state persistence.
 
### New features in this version:
- Creates a starter database when no save file exists  
- Automatically saves data to a file (`adv_employee_db_data.txt`)  
- Loads existing data when the program starts
- Full add/remove/view functionality with persistence

![Advanced Employee DB Screenshot/GIF](../_media/advatm.gif)

---

## Future Plans

- GUI version
- CSV import/export  
- Sorting employees (A–Z, salary, age)  
- Searching / filtering options  
- Password system for access control 
- Role-based access for managers  

---

## Requirements

Before running the programs, ensure the following:

1. **Python 3.x** is installed.
2. Install Python’s standard library: `pickle`, `os`

For instructions on installing Python and libraries, see [Python Installation Guide](../README.md#installing-python).

---

## Usage
In a **coding editor/environment** (e.g., VS Code, PyCharm) or directly from the command line:
- **Windows:** Command Prompt or PowerShell  
- **macOS / Linux:** Terminal

### Steps:  
1. **Navigate to the project folder:**
   ```bash
   cd mini-projects/EmployeeDatabase
2. **Run the program:**
- **Windows:**  
    ```bash
    python simple_employee_database.py
    ```
    or
    ```bash
    python employee_database.py
    ```
    or
    ```bash
    python adv_employee_db.py
- **macOS:**  
    ```bash
    python3 simple_employee_database.py
    ```
    or
    ```bash
    python3 employee_database.py
    ```
    or
    ```bash
    python3 adv_employee_db.py