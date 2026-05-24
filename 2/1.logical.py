# Logical operators combine conditions; the result is a boolean value.
# AND: returns True if all conditions are True.
# OR: returns True if at least one condition is True.
# NOT: negates a condition (True becomes False, and vice versa).

temp = int(input("Enter the temperature: "))

if temp > 16 and temp < 30:
    print("The weather is nice")
elif temp >= 30 or temp <= 36:
    print("The weather is hot")
elif not temp < 16:
    print("The weather is cold")
else:
    print("The weather is not nice")
