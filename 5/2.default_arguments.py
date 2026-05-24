# Default Arguments Example
# Functions can define parameters with default values. If the caller omits a default argument,
# the function uses the predefined value.
# Default arguments make function calls simpler and allow flexible calling patterns.

# Example function with default values for discount and tax.
def net_price(list_price, discount=0, tax=0.05):
    """Calculate the net price after discount and tax."""
    return list_price * (1 - discount) * (1 + tax)

# Call with all arguments provided.
print(net_price(500, 0.08, 0.08))
# Call with only the required argument; discount and tax use defaults.
print(net_price(566))
# Call with a custom discount while tax uses the default value.
print(net_price(599, 0.10))

import time

# Example function without default arguments.
def count(start, end):
    """Count from start to end, pausing for one second each step."""
    for x in range(start, end + 1):
        print(x)
        time.sleep(1)
    print("Done!")

# Count from 0 to 10.
count(0, 10)

# Example function with a default start value.
def count(end, start=1):
    """Count from start to end using a default starting value of 1."""
    for x in range(start, end + 1):
        print(x)
        time.sleep(1)
    print("Done!")

# Count from 1 to 10 using the default start.
count(10)


def count(end, start):
   
    for x in range(start, end + 1):
        print(x)
        time.sleep(1)
    print("Done!")

# Count from 26 to 30 using the default start.
count(30, 26)