def midpoint_calculator(point1, point2):
    x1, y1 = point1
    x2, y2 = point2
    return ((x1 + x2) / 2, (y1 + y2) / 2)

print("                    Mid-Point Calculator                    ")
print("------------------------------------------------------------")

x1 = float(input("\nEnter x-coordinate of Point 1: "))
y1 = float(input("Enter y-coordinate of Point 1: "))
x2 = float(input("Enter x-coordinate of Point 2: "))
y2 = float(input("Enter y-coordinate of Point 2: "))

point1 = (x1, y1)
point2 = (x2, y2)

midpoint = midpoint_calculator(point1, point2)

print(f"\nMid-point of {point1} and {point2} is: {midpoint}")
