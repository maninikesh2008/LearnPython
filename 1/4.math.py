# Python provides mathematical capabilities through built-in functions, the math module, and specialized modules like cmath.
import math  # import the math module to access additional mathematical functions
num1 = print(math.pi)
print(num1)
num1 = math.sqrt(16)  # use math.sqrt() to calculate the square root of 16
print(num1)
num1 = round(num1)  # use round() to round num1 to the nearest integer
print(num1)
num1 = num1 + 5  # add 5 to num1
num1 += 5  # augmented assignment: equivalent to num1 = num1 + 5
print(num1)
num1 -= 2  # augmented assignment to subtract 2 from num1
print(num1)
num1 *= 3  # augmented assignment to multiply num1 by 3
print(num1)
num1 /= 4  # augmented assignment to divide num1 by 4
print(num1)
num1 **= 2  # augmented assignment to raise num1 to the power of 2
print(num1)
remainder = num1 % 3  # modulus operator to find the remainder of num1 divided by 3
print(remainder)
num1 //= 2  # augmented assignment to perform floor division on num1 by 2

if num1 > 0:
    print(f"{num1} is positive.")
elif num1 < 0:
    print(f"{num1} is negative.")
else:
    print(f"{num1} is zero.")

num1 = abs(num1)  # use abs() to get the absolute value of num1

print(num1)  # output example

radius = int(input("Enter the radius of the circle: "))  # take user input for the radius
area_of_circle = math.pi * radius ** 2  # area of a circle (A = πr^2)
print(f"The area of the circle with radius {radius} is: {area_of_circle}")  # display the calculated area