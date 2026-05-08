import math
def apothem(side_length, number_of_sides):
    return side_length / (2 * math.tan(math.radians(180 / number_of_sides)))
def area(side_length, number_of_sides):
    perimeter = number_of_sides * side_length
    a=apothem(side_length, number_of_sides)
    return 0.5 * perimeter * a
def user_input():
    number_of_sides = int(input("Enter the number of sides: "))
    side_length = float(input("Enter the side's length: "))
    result=area(side_length, number_of_sides)
    print(f"{result:.2f}")
user_input()
