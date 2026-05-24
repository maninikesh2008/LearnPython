# In Python, the input() function collects data from the user and returns it as a string.
# When called, it pauses the program until the user presses Enter.

input_string = input("Please enter a string: ")  # collecting a string input
input_number = input("Please enter a number: ")  # collecting a number input (as string)
name = input("What is your name? ")  # collecting the user's name
age = input("How old are you? ")  # collecting the user's age (string)
# age = age + 1  # would raise an error because age is a string; convert to int first
age = int(age)  # convert the age input from string to integer
age = age + 1  # now we can add 1 to the age value


print(f"Hello, {name}! You are {age} years old.")  # using f-string to display collected information
print(f"You entered the string: {input_string}")  # displaying the string input
print(f"You entered the number: {input_number}")  # displaying the number input

# Mad Libs Game
print("\nLet's play a Mad Libs game!")
noun = str(input("Enter a noun: "))
verb = str(input("Enter a verb: "))
adjective = str(input("Enter an adjective: "))
adverb = str(input("Enter an adverb: "))
mad_libs_result = f"The {adjective} {noun} {verb} {adverb}."
print(mad_libs_result)  # displaying the result of the Mad Libs game
# Example: prompt for noun, verb, adjective, adverb and construct a sentence
# Example input: noun = "Lion", verb = "jumps", adjective = "lazy", adverb = "quickly"

# Calculate Area of a rectangle
print("\nLet's calculate the area of a rectangle!")
length = float(input("Enter the length of the rectangle: "))  # Collecting the length input and converting it to float
width = float(input("Enter the width of the rectangle: "))  # Collecting the width input and converting it to float

area = length * width  # calculating the area of the rectangle