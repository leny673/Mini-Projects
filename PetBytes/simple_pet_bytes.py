# E-Pet (PetBytes!) - A virtual pet simulation game.
# Updated code with dynamic pet types and improved user interaction.
import random

# Dictionary of pet types and their greetings
dPetTypes = {
    "Dog": {"Greeting": " says Woof woof!"},
    "Cat": {"Greeting": " says Meow!"},
    "Bird": {"Greeting": " says Tweet tweet!"},
    "Duck": {"Greeting": " says Quack quack!"},
    "Frog": {"Greeting": " says Ribbit ribbit!"},
    "Rabbit": {"Greeting": " says Thump thump!"},
}

class clPet:
    def __init__(self, strName):
        self.strPetName = strName
        self.intHunger = 5
        self.intBoredom = 5

        # Randomly choose a random (key, value) pair from the dictionary
        self.strPetType, self.petInfo = random.choice(list(dPetTypes.items()))
        print("🎉 Congratulations! 🎉")
        print(f"You adopted a {self.strPetType} and named them {self.strPetName}.")
        print(self.strPetName + self.petInfo["Greeting"], end="\n\n")

    def __str__(self):
        # String representation of the pet object
        return (f"{self.strPetType} - {self.strPetName} -"
                f"(Hunger: {self.intHunger}) (Boredom: {self.intBoredom})")

    def takeTurn(self):
        # Update pet's hunger and boredom levels over time
        # Decrease hunger/boredom randomly by anything between 0-2
        print("🕒 " + "-" * 15 + " TIME PASSES " + "-" * 15 + " 🕒")
        self.intHunger -= random.randint(0,2)
        self.intBoredom -= random.randint(0,2)
        # Check hunger level and print appropriate messages
        if self.intHunger < 4 and self.intHunger > 0:
            print(f"{self.strPetName} is Hungry!")
        elif self.intHunger < 1:
            print(f"{self.strPetName} has found an owner that will feed them!")
            print("\n")
            # Return after printing critical messages, prevents further checks from cluttering the output
            return
        # Check boredom level and print appropriate messages
        if self.intBoredom < 4 and self.intBoredom > 0:
            print(f"{self.strPetName} is so BORED!")
        elif self.intBoredom < 1:
            print(f"{self.strPetName} has run away to find some fun.")
            print("\n")
            return
        print("\n")

    def feedPet(self):
        # Increase hunger level by a random amount (between 3-5)
        self.intHunger += random.randint(3,5)
        print(f"You fed {self.strPetName}.\n")

    def playPet(self):
        # Increase boredom level by a random amount (between 3-5)
        self.intBoredom += random.randint(3,5)
        print(f"You played with {self.strPetName}.\n")

    def performAction(self, action):
        # Perform the action (feed or play) based on user choice
        if action == "feed":
            self.feedPet()
        elif action == "play with":
            self.playPet()

def displayPets(liPets):
    # First, we need to set up an integer variable
    # to allow users to choose a pet easily
    intNumber = 1
    # Iterate through the list of pets
    for obPet in liPets:
        # Print the index, and then the pet info
        print(f"{intNumber}. {obPet}")
        # Add one to the index so the next
        # pet will get their own number.
        intNumber += 1

def petChoice(liPets, petAction):
    while True:
        try:
            # Ask the user to enter the number of the pet they want to feed/play with.
            # We subtract 1 from the number they enter to change it to
            # the correct index for that pet.
            intIndex = int(input("Enter the number of the pet you want to {}: ".format(petAction)))-1
            # Use the index to call the perform_action method of the right pet from the list.
            liPets[intIndex].performAction(petAction)
            break
        except ValueError:
            print("⚠️ Invalid input. Please enter a valid number.")
        except IndexError:
            print("⚠️ Invalid index. Please choose a valid pet number.")

def welcomeUser ():
    print("*" * 50)
    print("*", "Welcome to PetBytes!".center(46), "*")
    print("*" * 50)

liPets = []
welcomeUser()
try:
    while True:
        print("Here are the options:")
        print("-"*20)
        print("1. Adopt a pet.")
        print("2. Feed a pet.")
        print("3. Play with a pet.")
        print("4. Check on pets.")
        print("5. Exit.")

        strMenu = input("What would you like to do? ")
        if (strMenu == "1"):
            strName = input("What is the pet's name? ")
            liPets.append(clPet(strName))
        elif (strMenu == "2"):
            # Notify if no pets available
            if len(liPets) == 0:
                print("❌ You have no pets to feed!\n")
            else:
                # This code is to feed the pet
                print("🐾 You chose to feed a pet: 🐾")
                displayPets(liPets)
                petChoice(liPets, "feed")
        elif (strMenu == "3"):
            # Notify if no pets available
            if len(liPets) == 0:
                print("❌ You have no pets to play with!\n")
            else:
                print("🐾 You chose to play with a pet: 🐾")
                displayPets(liPets)
                petChoice(liPets, "play with")
        elif (strMenu == "4"):
            # Notify if no pets available
            if len(liPets) == 0:
                print("❌ You have no pets!")
            else:
                intNumber = 1
                print("🐾 Here's the list of all your pets! 🐾")
                displayPets(liPets)
            print()
        elif (strMenu == "5"):
            print("\nThanks for stopping by! Goodbye!")
            break
        else:
            print("⚠️ Not a valid option. Try again.\n")
        for obPet in liPets:
            obPet.takeTurn()
            if obPet.intBoredom < 1 or obPet.intHunger < 1:
                liPets.remove(obPet)
except KeyboardInterrupt:
    print("\n\n⚠️ Program interrupted. Goodbye.")