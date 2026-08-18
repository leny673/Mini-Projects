# Employee Database - A simple employee database using a nested dictionary structure

# Nested dictionary of employees by full name and their information; age, salary, and position title
EmployeeDatabase = {
    "Alex Carter": {"age": 28, "salary": 70000.00, "title": "Game Designer"},
    "Jamie Lin": {"age": 32, "salary": 85000.00, "title": "Software Engineer"},
    "Taylor Kim": {"age": 30, "salary": 78000.00, "title": "Art Director"}
}

# Display the stored employees from the database (dictionary)
def listEmployee(EmployeeDatabase):
    # Formatting the output: < means left-align and > means right-align the text within a width of characters
    print(f"{'Name':<30} {'Age':<5} {'Salary':<15} {'Title':<15}")
    print("-" * 80)
    for name, info in EmployeeDatabase.items():
        print(f"{name:<30} {info['age']:>3}   ${info['salary']:>13,.2f}  {info['title']:<2}")
    print()

# Remove employee from the database (dictionary)
def removeEmployee(EmployeeDatabase):
    listEmployee(EmployeeDatabase)
    strRem = input("Enter the full name of the Employee you'd like to remove: ")
    # Checks if a specified key exists in the dictionary
    if strRem in EmployeeDatabase:
        del EmployeeDatabase[strRem]
        print(f"You have removed {strRem} from the database.\n")
    else:
        print(f"{strRem} was not found within the database.\n")
    return EmployeeDatabase

# Add a new employee to the database (dictionary)
def addEmployee(EmployeeDatabase):
    print("Here are the current employees in the database:")
    listEmployee(EmployeeDatabase)
    strName = input("Full name:")
    intAge = int(input("Age:"))
    intSalary = float(input("Salary:"))
    strTitle = input("Job title:")
    dTemp = {"age": intAge, "salary": intSalary, "title": strTitle}
    EmployeeDatabase[strName] = dTemp
    print(f"{strName} has been successfully added to the database.\n")
    return EmployeeDatabase

# Welcome message displayed at the start
print("*"*80)
print("*", "Welcome to PlayWorks' Employee Database!".center(76), "*")
print("*"*80)

while (True):
    # Show the menu options
    print("Choose an option:")
    print(" "*15, "[1]: View Employees\n"," "*14,"[2]: Add Employee")
    print(" "*15, "[3]: Remove Employee\n"," "*14,"[4]: Exit")
    # Ask the user for their choice
    strMenu = input("Enter here: ")
    print()
    if (strMenu == "1"):
        listEmployee(EmployeeDatabase)
    elif (strMenu == "2"):
        EmployeeDatabase = addEmployee(EmployeeDatabase)
    elif (strMenu == "3"):
        EmployeeDatabase = removeEmployee(EmployeeDatabase)
    elif (strMenu == "4"):
        print("Goodbye.")
        break
else:
    print("Try again.\n\n")