# Functions are reusable blocks of code. Define them with def, call them with parentheses, and use return to send back results.
# This file shows examples of functions with parameters, return values, and simple output.

def happy_bday(name, age):
    """Print a personalized birthday greeting."""
    print(f"Happy BD {name}")
    print("How old are you?")
    print(f"I am {age} years old")
    print()

# Call the birthday function with different names and ages.
happy_bday("Nick", 12)
happy_bday("Mick", 14)
happy_bday("John", 24)

def invoice(name, amount, due_date):
    """Print an invoice summary for a customer."""
    print(f"Hello {name}")
    print(f"Your bill of amount ${amount:.2f} is due on {due_date}.")

# Call invoice for several customers.
invoice("Joe", 100, "Jan01")
invoice("Jill", 190.02, "Jan01")
invoice("Kil", 100, "Feb01")

def add(x, y):
    """Return the sum of two numbers."""
    z = x + y
    return z

def sub(x, y):
    """Return the difference of two numbers."""
    z = x - y
    return z

def mul(x, y):
    """Return the product of two numbers."""
    z = x * y
    return z

def div(x, y):
    """Return the quotient of two numbers."""
    z = x / y
    return z

# Print the results of basic arithmetic function calls.
print(add(3, 7))
print(sub(10, 7))
print(mul(3, 7))
print(div(21, 7))

def create_fname(first, last):
    """Capitalize and combine first and last name into a full name."""
    first = first.capitalize()
    last = last.capitalize()
    return first + " " + last

print(create_fname("goog", "booB"))