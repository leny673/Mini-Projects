# Two File Challenges - Managing an employee databse with file persistence
import pickle, os

# Sava data from employee file
def saveData(dObj):
    # Open the file in binary write mode (wb)
    fPickle = open("./EmployeeDatabase/adv_employee_db_data.txt","wb")
    # Serialize and save the data object (dObj) into the file
    pickle.dump(dObj,fPickle)
    # Close the file after writing
    fPickle.close()

# Load data from employee file
def loadData():
    # Check if the file exists in the current directory
    if os.path.exists("./EmployeeDatabase/adv_employee_db_data.txt"):
        # If file exists, open in binary read mode (rb)
        fPickle = open("./EmployeeDatabase/adv_employee_db_data.txt","rb")
        # Deserialize and load the data object from the file
        dObj = pickle.load(fPickle)
        # Close the file after reading
        fPickle.close()
        # Return the loaded data object
        return dObj
    else:
        # If the file doesn't exist, create a temporary dictionary with employee data
        dObjTemp = {
            "Alex Carter": {"age": 28, "salary": 70000.00, "title": "Game Designer"},
            "Jamie Lin": {"age": 32, "salary": 85000.00, "title": "Software Engineer"},
            "Taylor Kim": {"age": 30, "salary": 78000.00, "title": "Art Director"}
        }
        # Save the temporary data to a file
        saveData(dObjTemp)
        # Return the temporary data
        return dObjTemp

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
    strRem = input("Enter the full name of the Employee you'd like to remove: ").strip()
    # Checks if a specified key exists in the dictionary
    # Look Before You Leap (LBYL) strategy
    if strRem in EmployeeDatabase:
        del EmployeeDatabase[strRem]
        print(f"You have removed {strRem} from the database.\n")
    else:
        print(f"{strRem} was not found within the database.\n")
    saveData(EmployeeDatabase)
    return EmployeeDatabase

# Add a new employee to the database (dictionary)
def addEmployee(EmployeeDatabase):
    print("Here are the current employees in the database:")
    listEmployee(EmployeeDatabase)

    while True:
        strName = input("Full name: ").strip()
        # Look Before You Leap (LBYL) strategy
        if len(strName) > 0:
            if strName in EmployeeDatabase:
                print(f"{strName} is already in the database.")
            else:
                break
        else:
            print("Invalid Input: Please enter a valid name.")

    while True:
        # Easier to Ask for Forgiveness than Permission (EAFP) strategy
        try:
            intAge = input("Age: ")
            # Look Before You Leap (LBYL) strategy
            if not intAge.isdigit() or int(intAge) < 0 or int(intAge) > 120:
                raise ValueError("Please enter a valid and non-negative age.")
            else:
                intAge = int(intAge)
                break
        except ValueError as ve:
            print("Invalid Input:", str(ve))

    while True:
        # Easier to Ask for Forgiveness than Permission (EAFP) strategy)
        try:
            intSalary = float(input("Salary (decimal format): "))
            break
        except ValueError:
            print("Invalid Input: Please enter in a decimal format (xx.xx).")

    while True:
        strTitle = input("Job title: ").strip()
        # Look Before You Leap (LBYL) strategy
        if len(strTitle) > 0:
            break
        else:
            print("Invalid Input: Please enter a valid job title.")

    dTemp = {"age": intAge, "salary": intSalary, "title": strTitle}
    EmployeeDatabase[strName] = dTemp
    saveData(EmployeeDatabase)
    print(f"{strName} has been successfully added to the database.\n")
    return EmployeeDatabase

# Load/Establish the employee database
EmployeeDatabase = loadData()

# Welcome message displayed at the start
print("*"*80)
print("*", "Welcome to PlayWorks' Employee Database!".center(76), "*")
print("*"*80)

# Easier to Ask for Forgiveness than Permission (EAFP) strategy
try:
    while True:
        # Show the menu options
        print("Choose an option:")
        print(" "*15, "[1]: View Employees\n"," "*14,"[2]: Add Employee")
        print(" "*15, "[3]: Remove Employee\n"," "*14,"[4]: Exit")
        # Ask the user for their choice
        strMenu = input("Enter here: ")
        print()
        # Look Before You Leap (LBYL) strategy
        if strMenu == "1":
            listEmployee(EmployeeDatabase)
        elif strMenu == "2":
            EmployeeDatabase = addEmployee(EmployeeDatabase)
        elif strMenu == "3":
            EmployeeDatabase = removeEmployee(EmployeeDatabase)
        elif strMenu == "4":
            print("Goodbye.")
            break
        else:
            print("Invalid option. Please try again.\n")
except KeyboardInterrupt:
    print("\n\nProgram interrupted. Goodbye.")