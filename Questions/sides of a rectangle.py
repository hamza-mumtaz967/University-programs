# Write a program that asks the user FOR  the Length of the sides of a rectangle. Then print
# the area and perimeter of the rectangle.
# The length of the diagonal

import math
from math import sqrt
length = float(input("Enter the length of the rectangle: "))
width = float(input("Enter the width of the rectangle: "))
area = length * width
perimeter = 2 * (length * width)
diagonal = math.sqrt(length**2 + width**2)
print("Area of rectangle is:", area)
print("Perimeter of rectangle is:", perimeter)
print("Length of diagonal is:", diagonal)

