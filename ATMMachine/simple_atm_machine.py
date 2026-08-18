# ATM Machine - A simple ATM simulation program

# Start with some $$
flSavBal = 500.99
flChkBal = 100.31

# Function to ask for another transaction after completing one
def anotherTransaction():
    strMore = input("\nWould you like another transaction (y/n)? ")
    if (strMore == "n"):
        print("Thank you for banking with us.\n")
        return False
    elif (strMore == "y"):
        print("")
        return True
    else:
        print("Sorry - that's not a valid choice\n")
        return anotherTransaction()

# Welcome UI Message
print("#"*80)
print("#", "Welcome to the ATM".center(76), "#")
print("#"*80)

# Create a loop for the program
while (True):
    # Show the menu options
    print("Choose an option:")
    print(" "*15, "[1] Deposit\n"," "*14,"[2] Withdrawal")
    print(" "*15, "[3] Check Balance\n"," "*14,"[4] Exit")
    # Ask the user for their choice
    strMenu = input("Enter here: ")
    if (strMenu == "1"):
        # User chose to deposit
        print("Select the account to deposit into:")
        print(" " * 15, "[1] Checking\n", " " * 14, "[2] Savings")
        # Ask the user which account to deposit into
        strAcc = input("Enter here: ")
        if (strAcc == "1"):
            # Ask for amount and deposit it into checking
            depositAmount = float(input("Enter amount to deposit: $"))
            flChkBal += depositAmount
            flChkBal = round(flChkBal, 2)
            print("Deposit completed.")
            print(f"New checking balance: ${flChkBal}")
            if anotherTransaction() == False:
                break
        elif (strAcc == "2"):
            # Ask for amount and deposit it into savings
            depositAmount = float(input("Enter amount to deposit: $"))
            flSavBal += depositAmount
            flSavBal = round(flSavBal, 2)
            print("Deposit completed.")
            print(f"New savings balance: ${flSavBal}")
            if anotherTransaction() == False:
                break
        else:
            # Invalid choice, so continue back to main menu
            print("Sorry - that's not a valid choice\n")
            continue
    elif (strMenu == "2"):
        # User chose to withdraw
        print("Select the account to withdraw from:")
        print(" " * 15, "[1] Checking\n", " " * 14, "[2] Savings")
        # Ask the user which account to withdraw from
        strAcc = input("Enter here: ")
        if (strAcc == "1"):
            # Ask for amount to withdraw from checking
            withdrawAmount = float(input("Enter the amount you wish to withdraw: $"))
            # Make sure balance does not go below zero
            if withdrawAmount > flChkBal:
                print("Insufficient funds in checking.")
            else:
                # Withdraw amount from checking
                flChkBal -= withdrawAmount
                flChkBal = round(flChkBal, 2)
                print("Transaction completed.")
                print(f"New checking balance: ${flChkBal}")
                if anotherTransaction() == False:
                    break
        elif (strAcc == "2"):
            # Ask for amount to withdraw from savings
            withdrawAmount = float(input("Enter the amount you wish to withdraw: $"))
            # Make sure balance does not go below zero
            if withdrawAmount > flSavBal:
                print("Insufficient funds in savings.")
            else:
                # Withdraw amount from savings
                flSavBal -= withdrawAmount
                flSavBal = round(flSavBal, 2)
                print("Transaction completed.")
                print(f"New savings balance: ${flSavBal}")
                if anotherTransaction() == False:
                    break
        else:
            # Invalid choice, so continue back to main menu
            print("Sorry - that's not a valid choice\n")
            continue
    elif (strMenu == "3"):
        # Display current balances
        print("#" * 80)
        print("#", "Current Balances".center(76), "#")
        checkAmount = f"${flChkBal} #"
        savingsAmount = f"${flSavBal} #"
        print("# Checking account:", checkAmount.rjust(60))
        print("# Savings account:", savingsAmount.rjust(61))
        print("#" * 80)
    elif (strMenu == "4"):
        # Exit the program
        print("Thank you for banking with us.\n")
        break
    else:
        print ("Sorry - that's not a valid choice")
    print("")
