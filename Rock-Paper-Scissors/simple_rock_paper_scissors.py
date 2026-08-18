# Rock, Paper, Scissors - A simple command-line game where the player competes against the computer.
import random

# Variables to keep track of the game stats
Round = 0
PlayerWins = 0
ComputerWins = 0

# Function to handle the user's choice of rock, paper, or scissors
def userGuess():
    # This loop will continue asking for input until a valid choice is given
    while (True):
        # Prompt the user for input, stripping any extra spaces and converting it to lowercase
        strGuess = input("(r)ock, (p)aper, or (s)cissors? ").strip().lower()
        # Check for valid input and exit the loop if valid input is given
        if (strGuess == "r" or strGuess == "rock"):
            strReturn = "r"
            print("You chose rock 🪨.")
            break
        elif (strGuess == "p" or strGuess == "paper"):
            strReturn = "p"
            print("You chose paper 📄.")
            break
        elif (strGuess == "s" or strGuess == "scissors"):
            strReturn = "s"
            print("You chose scissors ✂️.")
            break
        # Handle invalid input and continue looping
        else:
            print("That isn't a valid response. Try again.\n")
    # Return the user's valid choice
    return strReturn

# Function to randomly select rock, paper, or scissors for the computer
def compGuess():
    # List of possible choices the computer can make and randomly choose one
    arChoices = ["r", "p", "s"]
    strReturn = random.choice(arChoices)
    # Display the computer's choice
    if (strReturn == "r"):
        print("The computer chose rock 🪨.")
    elif (strReturn == "p"):
        print("The computer chose paper 📄.")
    else:
        print("The computer chose scissors ✂️.")
    # Return the computer's choice
    return strReturn

# Function to determine who won the round
# Will return 't' for tie, 'c' for computer win, or 'u' for user win
def whoWon(strU, strC):
    if (strC == strU):
        # If the choices are the same, it's a tie
        print("It's a tie.")
        return "t"
    else:
        # Logic to decide who wins based on the combinations
        if (strU == "r"):
            if (strC == "p"):
                print("Computer wins!")
                return "c"
            else:
                print("You win!")
                return "u"
        elif (strU == "p"):
            if (strC == "r"):
                print("You win!")
                return "u"
            else:
                print("Computer wins!")
                return "c"
        else:
            if (strC == "r"):
                print("Computer wins!")
                return "c"
            else:
                print("You win!")
                return "u"

# Function to ask the player if they want to start a new game
def NewRound():
    while True:
        # Ask the user if they want to play another round
        NewRound = input("Would you like to play again (y/n)? ").strip().lower()
        # If yes, reset game variables and exit the loop to start the new game
        if (NewRound == "y"):
            print("\nStarting a new game...\n")
            global Round, PlayerWins, ComputerWins
            Round = 0
            PlayerWins = 0
            ComputerWins = 0
            break
        # If no, end the game and exit the program
        elif (NewRound == "n"):
            print("\nThanks for playing! Goodbye!")
            exit()
        # Handle invalid input and continue looping
        else:
            print("That isn't a valid response. Try again.\n")

# Welcome message displayed at the start of the game
print("#"*80)
print("#", "Welcome to Rock, Paper, Scissors!".center(76), "#")
print("#", "Player vs. Computer".center(76), "#")
print("#", "Be the first to win 2 rounds and claim victory!".center(76), "#")
print("#"*80)

# Main game loop
while True:
    # Increment the round counter as new round is starting and display it along with the current scores
    Round += 1
    print(f"\nRound {Round}")
    print(f"Player ({PlayerWins}) - ({ComputerWins}) Computer".center(80))

    # Get guesses from the player and the computer
    PlayerGuess = userGuess()
    ComputerGuess = compGuess()

    # Determine the winner of the round
    Winner = whoWon(PlayerGuess, ComputerGuess)

    # Update scores based on the winner of the round and increment the winner's win count
    if (Winner == "c"):
        ComputerWins += 1
    elif (Winner == "u"):
        PlayerWins += 1

    # Display the current score after each round
    print(f"Player ({PlayerWins}) - ({ComputerWins}) Computer\n".center(80))

    # Check if the computer/player won the game (2 wins) and ask the player if they want to play again
    if ComputerWins == 2:
        print(f"Better luck next time! The computer won in {Round} rounds!\n")
        NewRound()
    elif PlayerWins == 2:
        print(f"Congratulations! You won the game in {Round} rounds!\n")
        NewRound()