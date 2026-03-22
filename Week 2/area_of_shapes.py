#math library
import math

#area of square
side = float (input("what is the length of a side of the square?"))
area =  side ** 2
print(f"the area of the square is {area}")

#area of a rectangle
side = float (input("what is the length of the rectangle?"))
area = side ** 2
print(f"the area of the rectangle is {area}")

#area of a circle
radius = float (input("what is the radius of the circle?"))
#We could use the valor of pi(3,14), or use the library
area = math.pi * radius ** 2
print(f"the area of the circle is {area}")

# Enhancement: cm to m conversion
# For this enhancement, the code above could simply be updated, but it is
# duplicated here so that the above code is not confusing when it is viewed

#area of square
side = float(input("What is the length of a side of the square (cm^2)? "))
area = side ** 2

print(f"The area of the square is: {area / 10000} m^2")

# Area of a rectangle
length = float(input("What is the length of rectangle (in cm)? "))
width = float(input("What is the width of the rectangle (in cm)? "))
area = length * width
print(f"The area of the rectangle is: {area} cm^2")
print(f"The area of the rectangle is: {area / 10000} m^2")

# Area of a circle
radius = float(input("What is the radius of the circle (in cm)? "))
area = math.pi * (radius ** 2)
print(f"The area of the circle is: {area} cm^2")
print(f"The area of the circle is: {area / 10000} m^2")
