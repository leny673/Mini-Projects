# E-Pet Evolution (PetBytes!) - A virtual pet simulation game.
# Original code provided with Fish and Dog classes.
import random

class clPet:
    def __init__(self, strName):
        self.strPetName = strName
        self.intHunger = 5
        self.intBoredom = 5

    def takeTurn(self):
        print("-- TIME PASSES --")
        self.intHunger -= random.randint(0,3)
        self.intBoredom -= random.randint(0,3)
        if self.intHunger < 4 and self.intHunger > 0:
            print(f"{self.strPetName} is hungry!")
        elif self.intHunger < 1:
            print(f"{self.strPetName} has found an owner that will feed them!")
            print("\n")
            return
        if self.intBoredom < 4 and self.intBoredom > 0:
            print(f"{self.strPetName} is so BORED!")
        elif self.intBoredom < 1:
            print(f"{self.strPetName} has run away to find some fun.")
            print("\n")
            return
        print("\n")

    def feedPet(self):
        self.intHunger += 5
        print(f"You fed {self.strPetName}.\n")

    def playPet(self):
        self.intBoredom += 5
        print(f"You played with {self.strPetName}.\n")

class clPetFish(clPet):
    def __init__(self, strName):
        super().__init__(strName)
        self.type = "Fish"
        print(f"You adopted a {self.type.lower()} and named them {strName}.")
        print(f"{strName} does a happy swim in circles to greet you!", end="\n\n")

    def __str__(self):
        return f"{self.strPetName} - {self.type} - (Hunger: {self.intHunger}) (Boredom: {self.intBoredom})"

    def playPet(self):
        self.intBoredom += 5
        print(f"You splashed around with {self.strPetName}.\n")

class clPetDog(clPet):
    def __init__(self, strName):
        super().__init__(strName)
        self.type = "Dog"
        print(f"You adopted a {self.type.lower()} and named them {strName}.")
        print(f"{strName} says Woof woof!", end="\n\n")

    def __str__(self):
        return f"{self.strPetName} - {self.type} - (Hunger: {self.intHunger}) (Boredom: {self.intBoredom})"

    def playPet(self):
        self.intBoredom += 5
        print(f"You played fetch with {self.strPetName}.\n")

# New subclasses for new animal types
class clPetCat(clPet):
    def __init__(self, strName):
        super().__init__(strName)
        self.type = "Cat"
        print(f"You adopted a {self.type.lower()} and named them {strName}.")
        print(f"{strName} says Meow!", end="\n\n")

    def __str__(self):
        return f"{self.strPetName} - {self.type} - (Hunger: {self.intHunger}) (Boredom: {self.intBoredom})"

    def playPet(self):
        self.intBoredom += 5
        print(f"You had {self.strPetName} chase a laser pointer.\n")


class clPetBird(clPet):
    def __init__(self, strName):
        super().__init__(strName)
        self.type = "Bird"
        print(f"You adopted a {self.type.lower()} and named them {strName}.")
        print(f"{strName} says Tweet tweet!", end="\n\n")

    def __str__(self):
        return f"{self.strPetName} - {self.type} - (Hunger: {self.intHunger}) (Boredom: {self.intBoredom})"

    def playPet(self):
        self.intBoredom += 5
        print(f"You whistled a tune with {self.strPetName}.\n")

def displayPets(liPets):
    intNumber = 1
    for obPet in liPets:
        print(f"{intNumber}. {obPet}")
        intNumber += 1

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
            print("\nWe have the following animals:")
            print("1. Fish")
            print("2. Dogs")
            print("3. Cats")
            print("4. Birds")
            strType = input("What do you want to adopt? ")
            strName = input("What is the pet's name? ")
            if (strType == "1"):
                # Fish
                liPets.append(clPetFish(strName))
            elif (strType == "2"):
                # Dog
                liPets.append(clPetDog(strName))
            elif (strType == "3"):
                # Cat
                liPets.append(clPetCat(strName))
            elif (strType == "4"):
                # Bird
                liPets.append(clPetBird(strName))
            else:
                print("We don't have any of those.\n")
            # We moved the takeTurn( ) here so you can
            # check on pets without taking a turn.
            for obPet in liPets:
                obPet.takeTurn()
        elif (strMenu == "2"):
            if len(liPets) == 0:
                print("You have no pets to feed!\n")
            else:
                print("\nYou chose to feed a pet.")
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
                try:
                    # Ask the user to enter the number of the pet they want to feed.
                    # We subtract 1 from the number they enter to change it to
                    # the correct index for that pet.
                    intIndex = int(input("Enter the number of the pet you want to feed: "))-1
                    # Use the index to call the feedPet method of the right pet from the list.
                    liPets[intIndex].feedPet()
                except ValueError:
                    print("Invalid input. Please enter a valid number.\n")
                except IndexError:
                    print("Invalid index. Please choose a valid pet number.\n")
            for obPet in liPets:
                obPet.takeTurn()
        elif (strMenu == "3"):
            if len(liPets) == 0:
                print("You have no pets to play with!\n")
            else:
                print("\nYou chose to play with a pet.")
                displayPets(liPets)
                try:
                    intIndex = int(input("Enter the number of the pet you want to play with: ")) - 1
                    liPets[intIndex].playPet()
                except ValueError:
                    print("Invalid input. Please enter a valid number.")
                except IndexError:
                    print("Invalid index. Please choose a valid pet number.")
            for obPet in liPets:
                obPet.takeTurn()
        elif (strMenu == "4"):
            if len(liPets) == 0:
                print("You have no pets!")
            else:
                intNumber = 1
                print("You check in on your pets:")
                displayPets(liPets)
            print()
        elif (strMenu == "5"):
            print("\nThanks for stopping by! Goodbye!")
            break
        else:
            print("Not a valid option. Try again.\n")
        for obPet in liPets:
            if obPet.intBoredom < 1 or obPet.intHunger < 1:
                liPets.remove(obPet)
except KeyboardInterrupt:
    print("\n\nProgram interrupted. Goodbye.")