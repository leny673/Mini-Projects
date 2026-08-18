# Rock, Paper, MODULES - Main program to run the Rock, Paper, Scissors game using the module
import rock_paper_scissors_module as rps

# Welcome message displayed at the start of the game
print("#"*80)
print("#", "Welcome to Rock, Paper, Scissors!".center(76), "#")
print("#", "Player vs. Computer".center(76), "#")
print("#", "Be the first to win 2 rounds and claim victory!".center(76), "#")
print("#"*80)

# Main game loop
try:
    while True:
        # Increment the round counter as new round is starting and display it along with the current scores
        rps.Round += 1
        print(f"\nRound {rps.Round}")
        print(f"Player ({rps.PlayerWins}) - ({rps.ComputerWins}) Computer".center(80))

        # Get guesses from the player and the computer
        PlayerGuess = rps.userGuess()
        ComputerGuess = rps.compGuess()

        # Determine the winner of the round
        Winner = rps.whoWon(PlayerGuess, ComputerGuess)

        # Update scores based on the winner of the round and increment the winner's win count
        if (Winner == "c"):
            rps.ComputerWins += 1
        elif (Winner == "u"):
            rps.PlayerWins += 1

        # Display the current score after each round
        print(f"Player ({rps.PlayerWins}) - ({rps.ComputerWins}) Computer\n".center(80))

        # Check if the computer/player won the game (2 wins) and ask the player if they want to play again
        if rps.ComputerWins == 2:
            print(f"Better luck next time! The computer won in {rps.Round} rounds!\n")
            rps.NewRound()
        elif rps.PlayerWins == 2:
            print(f"Congratulations! You won the game in {rps.Round} rounds!\n")
            rps.NewRound()
except KeyboardInterrupt:
    print("\n\nProgram interrupted. Goodbye.")