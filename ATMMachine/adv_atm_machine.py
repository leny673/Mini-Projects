# OOP ATM - Simulate a simple ATM with checking and savings accounts

class BankAccount:
    def __init__(self, strName, intBalance):
        self.name = strName
        self.balance = intBalance
    def withdraw(self, amount):
        # Withdraw a specified amount if sufficient funds are available
        if self.balance >= amount:
            self.balance -= amount
            print(f"You have withdrawn ${amount:.2f} from {self.name}. New balance: ${self.balance:.2f}")
        else:
            print("Insufficient funds.")
    def deposit(self, amount):
        # Deposit a specified amount into the account
        self.balance += amount
        print(f"You have deposited ${amount:.2f} into {self.name}. New balance: ${self.balance:.2f}")
    def ckBalance(self):
        print("You have ${0:.2f} in {1}.".format(self.balance, self.name))
        print("\n")
# Savings account class inheriting from BankAccount
class SavingsAcct(BankAccount):
    def __init__(self, strName, intBalance):
        # Call the parent class constructor
        super().__init__(strName, intBalance)
        print("You have created savings account: {0}".format(strName))
# Checking account class inheriting from BankAccount
class CheckingAcct(BankAccount):
    def __init__(self, strName, intBalance):
        # Call the parent class constructor
        super().__init__(strName, intBalance)
        print("You have created checking account: {0}".format(strName))
        self.checkNumber = 1000
    def writeCheck(self, flAmount):
        # Write a check for a specified amount if sufficient funds are available
        if self.balance >= flAmount:
            self.balance -= flAmount
            print("You have written check #{0} for ${1:.2f}.".format(self.checkNumber, flAmount))
            self.checkNumber += 1
        else:
            print("Insufficient funds.")

# Display the main menu and return user's choice
def mainMenu():
    print("$"*80)
    print("$$","  CashCache Bank  ".center(74),"$$")
    print("$"*80)
    print("Choose an option:")
    print("1. Add an Account")
    print("2. Check Balance")
    print("3. Deposit Money")
    print("4. Withdraw Money")
    print("5. Write a Check")
    print("6. Make a Transfer")
    print("7. Exit")
    strTmp = input("Enter Choice Here: ")
    return strTmp
# Show existing accounts and their balances
def showAccounts(lisAccounts, enterToggle):
    intIndex = 1 # Initialize account index
    for acc in lisAccounts:
        str1 = str(intIndex) + ".".ljust(5)
        str2 = str(acc.name).ljust(30, ".")
        str3 = "${0:.2f}".format(acc.balance).rjust(20, ".")
        print(str1 + str2 + str3) # Print account details
        intIndex += 1 # Increment index for the next account
    if enterToggle:
        pressEnter()
# Pause for user input to continue (Clear the screen after input)
def pressEnter():
    input("\nPress Enter/Return to continue...")
    print("\n"*30)
# Create a new account based on user input
def createAccount(lisAccounts):
    while True:
        try:
            strAccountType = input("Do you want a (1) Checking or (2) Savings account? ")
            if strAccountType == "1" or strAccountType == "2":
                break
            else:
                raise ValueError
        except ValueError:
            print("Please enter a valid number choice for the account type.")
    strAcctName = input("What should the account be called? ")
    if strAccountType == "1":
        # Create checking account
        lisAccounts.append(CheckingAcct(strAcctName, 100))
    elif strAccountType == "2":
        # Create savings account
        lisAccounts.append(SavingsAcct(strAcctName, 250))
    else:
        print("Invalid Input.")
    showAccounts(lisAccounts, True)
    return lisAccounts
# Select an account from the list and return its index
def selectAccount(lisAccounts, action, actionMsg):
    while True:
        try:
            strAccount = input(actionMsg) # Prompt for account choice
            if strAccount.isnumeric() and 1 <= int(strAccount) <= len(lisAccounts):
                intIndex = int(strAccount) - 1 # Convert to list index
                if action == "writeCheck":
                    if isinstance(lisAccounts[intIndex], CheckingAcct):
                        break # Valid check account, exit loop
                    else:
                        print("This account does not support checks.")
                        pressEnter()
                        intIndex = -1 # Exit function if invalid
                        break
                else:
                    break # Valid account choice, exit loop
            else:
                raise ValueError
        except ValueError:
            print("Please enter a valid number choice for the account.\n")
    return intIndex 
# Perform transactions such as deposit, withdrawal, or check writing
def makeTransaction(lisAccounts, action, actionMsg, amountMsg, errorMsg):
    # Check if there are accounts available to perform transactions
    if len(lisAccounts) == 0:
        print("\nNo accounts found. Please create an account first!")
        pressEnter()
        return
    
    showAccounts(lisAccounts, False)
    print()
    intIndex = selectAccount(lisAccounts, action, actionMsg) # Get selected account index
    if intIndex == -1:
        return # Exit if invalid account for check writing
    while True:
        try:
            strAmount = input(amountMsg) # Prompt for transaction amount
            flAmount = float(strAmount) # Convert to float

            if flAmount <= 0: # Check for non-positive amount (Raise error for invalid amount) 
                raise ValueError # Execute the transaction based on action type 
            if action == "makeDeposit": 
                lisAccounts[intIndex].deposit(flAmount) # Deposit amount 
            elif action == "makeWithdrawal": 
                lisAccounts[intIndex].withdraw(flAmount) # Withdraw amount 
            elif action == "writeCheck": 
                lisAccounts[intIndex].writeCheck(flAmount) # Write check 
            else: 
                print("Invalid action specified.") 
            break # Exit loop on successful transaction 
        except ValueError: 
            print(errorMsg) 
    pressEnter()

# Transfer money between two accounts
def makeTransfer(lisAccounts):
    if len(lisAccounts) < 2:
        print("\nAt least two accounts are required to make a transfer.")
        pressEnter()
        return
    
    showAccounts(lisAccounts, False)
    print()
    while True:
        try:
            # Select source account
            strFromAccount = selectAccount(lisAccounts, "makeTransfer", "Which account do you want to transfer FROM? ")
            strToAccount = selectAccount(lisAccounts, "makeTransfer", "Which account do you want to transfer TO? ")
            if (strFromAccount != strToAccount):
                flAmount = float(input("How much do you want to transfer? "))
                if flAmount <= 0:
                    raise ValueError("Please enter a valid amount to transfer.")
                elif lisAccounts[strFromAccount].balance < flAmount:
                    print("\nInsufficient funds in the source account.")
                    pressEnter()
                    return
                else:
                    # Perform the transfer
                    lisAccounts[strFromAccount].balance -= flAmount
                    lisAccounts[strToAccount].balance += flAmount
                    print(f"\nSuccessfully transferred ${flAmount:.2f} from {lisAccounts[strFromAccount].name} to {lisAccounts[strToAccount].name}.")
                    showAccounts(lisAccounts, False)
                    pressEnter()
                    return
            else:
                print("\nSource and destination accounts must be different.\n")
        except ValueError as ve:
            print(ve)
    
lisAccounts = [] # Initialize list to store accounts

try:
    while True:
        strMenu = mainMenu() # Display menu and get user choice
        if strMenu == "1":
            createAccount(lisAccounts) # Add a new account
        elif strMenu == "2":
            if len(lisAccounts) == 0: 
                print("\nNo accounts found. Please create an account first!")
                pressEnter()
            else:
                showAccounts(lisAccounts, True) # Show balances of existing accounts
        elif strMenu == "3":
             # Process deposit
                makeTransaction(lisAccounts,
                                "makeDeposit",
                                "Which account do you want to deposit into? ",
                                "How much do you want to deposit? ",
                                "Please enter a valid amount to deposit.")
        elif strMenu == "4":
             # Process withdrawal
                makeTransaction(lisAccounts,
                                "makeWithdrawal",
                                "Which account do you want to withdraw from? ",
                                "How much do you want to withdraw? ",
                                "Please enter a valid amount to withdraw.")
        elif strMenu == "5":
             # Process check writing
                makeTransaction(lisAccounts,
                                "writeCheck",
                                "Which account do you want to write a check from? ",
                                "How much is the check? ",
                                "Please enter a valid amount.")
        elif strMenu == "6":
            # Process transfer between accounts
            makeTransfer(lisAccounts)
        elif strMenu == "7":
            print("\nThank you for banking with us. Have a great day!\n")
            break # Exit the main loop
        else:
            print("Invalid input. Please select a valid option.")
            pressEnter()
except KeyboardInterrupt:
    print("\n\nProgram interrupted. Goodbye.\n")