# Variables are containers for storing data values.
# Python does not require explicit variable declarations.
# A variable is created the moment you assign a value to it.
# Variables do not need a predefined type and can change type after being set.
# Types: str, int, float, bool

first_name = "John"  # string
age = 30  # int
height = 5.9  # float
height2 = "5.9"  # string
is_student = True  # bool
# Multiple assignment
x, y, z = 1, 2.5, "Hello"  # int, float, string
# Output variables
print(first_name)
print(age)
print(height)
print(height2)
print(is_student)
print(x, "\n", y, z)
print(y)
print(z)        
print(f"First Name: {first_name}, Age: {age}, Height: {height}, Is Student: {is_student}")  # multiple variables in one print statement


if is_student:
    print(f"{first_name} is a student.")
else:
    print(f"{first_name} is not a student.")

if if_online := False:  # using the walrus operator to assign and check in one expression
    print(f"{first_name} is Online.")
else:
    print(f"{first_name} is not Online.")