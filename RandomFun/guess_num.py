# Number Guessing Game - User has 3 chances to guess a random number between 1 and 10

# Imports the random module for use
import random
# Total chances to guess is 3
chancesToGuess = 3
intSecretNumber = random.randint(1, 10)
# The line above uses the random module's randint (random integer)
# function to generate a random int between 1 and 10.
# The random number is assigned to the variable "intSecretNumber"

# "❤" * chancesToGuess will print the "❤" the number of times by chancesToGuess
print("Lives: " + "❤" * chancesToGuess)
intUserGuess = int(input("Guess a number between 1 and 10: "))
# This line of code asks the user to input a number between 1 and 10,
# converts their input string to an int,
# and then assigns it to "intUserGuess".
chancesToGuess -= 1 # Guess made, so subtract one

# While user's guess is not correct, and they still have chances left
# let them keep guessing
while (intUserGuess != intSecretNumber) and (chancesToGuess > 0):
    print("\nLives: " + "❤" * chancesToGuess)

    # If user's guess is greater than secret number, let them know
    if intUserGuess > intSecretNumber:
        print(str(intUserGuess) + " is too high!")
    # Or if user's guess is less than secret number, let them know
    elif intUserGuess < intSecretNumber:
        print(str(intUserGuess) + " is too low!")

    intUserGuess = int(input("Try again! Guess a number between 1 and 10: "))
    chancesToGuess -= 1

# End of the game: check the result of the user's final guess
print("\nGAME OVER!")
if intUserGuess == intSecretNumber:
    # If user guessed correct, let them know
    print("Well done! You guessed the secret number. It was " + str(intUserGuess))
elif abs(intUserGuess - intSecretNumber) == 1:
    # Or if user guessed by 1 number off, let them know
    print("You were so close! The secret number was " + str(intSecretNumber))
else:
    # Otherwise, let them know they were incorrect
    print("Incorrect! The secret number was " + str(intSecretNumber))