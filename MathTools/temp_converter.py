# Universal Temperature Converter - Converts between Celsius, Fahrenheit, and Kelvin

# Show the UI
print("#" * 80)
print("#" * 9, " " * 60, "#"*9)
print("#" * 9, "Temperature Converter".center(60), "#" * 9)
print("#" * 9, " " * 60, "#"*9)
print("#" * 80)
# Welcome the user
print("\nWelcome to the Temperature Converter!")
print("We offer temperature conversions between the three most common"
      "\ntemperature scales: Celsius (°C), Fahrenheit (°F), and Kelvin (K).")
print("\nPlease choose an option from the menu below:")
# Show the menu options
print("(1) Convert Celsius (°C) to Fahrenheit (°F)")
print("(2) Convert Celsius (°C) to Kelvin (K)")
print("(3) Convert Fahrenheit (°F) to Celsius (°C)")
print("(4) Convert Fahrenheit (°F) to Kelvin (K)")
print("(5) Convert Kelvin (K) to Celsius (°C)")
print("(6) Convert Kelvin (K) to Fahrenheit (°F)")
# Get input from the user.
choice = input("\nEnter your choice: ")

# if the user chooses 1, do C to F
if choice == "1":
    # ask for degrees in C
    Celsius = float(input("\nEnter temperature in Celsius (°C): "))
    # do the calculation; F = (C x (9/5)) + 32
    Fahrenheit = (Celsius * (9/5)) + 32
    Fahrenheit = round(Fahrenheit, 2)
    print(f"{Celsius}°C is equal to {Fahrenheit}°F")
# if the user chooses 2, do C to K
elif choice == "2":
    # ask for degrees in C
    Celsius = float(input("\nEnter temperature in Celsius (°C): "))
    # do the calculation; K = C + 273.15
    Kelvin = round((Celsius + 273.15), 2)
    print(f"{Celsius}°C is equal to {Kelvin}K")
# if the user chooses 3, do F to C
elif choice == "3":
    # ask for degrees in F
    Fahrenheit = float(input("\nEnter temperature in Fahrenheit (°F): "))
    # do the calculation; C = (F - 32) / (9/5)
    Celsius = (Fahrenheit - 32) / (9/5)
    Celsius = round(Celsius, 2)
    print(f"{Fahrenheit}°F is equal to {Celsius}°C")
# if the user chooses 4, do F to K
elif choice == "4":
    # ask for degrees in F
    Fahrenheit = float(input("\nEnter temperature in Fahrenheit (°F): "))
    # do the calculation; K = ((F - 32) / (9/5)) + 273.15
    Kelvin = ((Fahrenheit - 32) / (9/5)) + 273.15
    Kelvin = round(Kelvin, 2)
    print(f"{Fahrenheit}°F is equal to {Kelvin}K")
# if the user chooses 5, do K to C
elif choice == "5":
    # ask for degrees in K
    Kelvin = float(input("\nEnter temperature in Kelvin (K): "))
    # do the calculation; C = K - 273.15
    Celsius = round((Kelvin - 273.15), 2)
    print(f"{Kelvin}K is equal to {Celsius}°C")
# if the user chooses 6, do K to F
elif choice == "6":
    # ask for degrees in K
    Kelvin = float(input("\nEnter temperature in Kelvin (K): "))
    # do the calculation; F = ((K - 273.15) * (9/5)) + 32
    Fahrenheit = ((Kelvin - 273.15) * (9/5)) + 32
    Fahrenheit = round(Fahrenheit, 2)
    print(f"{Kelvin}K is equal to {Fahrenheit}°F")
# if the user enters anything else, give an error message
else:
    print("Invalid choice detected. Please restart and select a valid option.")