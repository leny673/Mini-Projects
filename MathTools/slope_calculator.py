# This calculator app will solve for the slope of a line given two points by the user

# Simple User Interface
print(" Slope of a Line Given Two Points Calculator")
print("---------------------------------------------")

# Request user to input points in order to calculate the slope of a line
# Convert user input (string) to a number (int)
x1 = int(input("Point 1\nX Value: "))
y1 = int(input("Y Value: "))
x2 = int(input("\nPoint 2\nX Value: "))
y2 = int(input("Y Value: "))

# Solve for the slope of a line (rise over run) : (y2 - y1) / (x2 - x1)
# Convert to numbers (int) back to a string to be able to print
rise, run = y2 - y1, x2 - x1
slopeOfLine = str(rise / run)
rise, run = str(rise), str(run)

# Return (print) the calculations to the user
print(f"\nGiven P1({x1},{y1}) and P2({x2},{y2}), the "
      f"slope of the line is {rise}/{run}, which is equivalent to {slopeOfLine}.")