# Type casting in Python is converting a value from one data type to another.
# Common approaches are implicit (automatic) and explicit (manual) conversion.

# 1. Implicit type conversion
# Implicit conversion happens automatically when mixing types in an expression; Python promotes values safely.

# For example, if we add an integer to a float, Python converts the integer to a float before performing the operation.

x = 5  # int
y = 3.2  # float
result = x + y  # Implicitly converts x to float
print(f"Implicit Conversion: {result}")  # Output: 8.2
# In this example, the integer 5 is implicitly converted to a float before the addition operation, resulting in a float output.


# 2. Explicit type conversion
# Use built-in functions like int(), float(), and str() to convert types manually when needed.

# Example of explicit type conversion

num_str = "50"        # string
num_int = int(num_str)  # converting string to integer
result = num_int + 10
result_str = str(result)  # converting the result back to string
num_bool = bool(num_int)
num_int2 = 0
num_bool2 = bool(num_int2)
print("Result:", result)
print("Type of result:", num_str, type(num_str))  # checking the type of num_str
print("Type of result:", num_int, type(num_int))  # checking the type of num_int
print("Type of result:", result, type(result))  # use type() to inspect the result type
print("Type of result:", result_str, type(result_str))  # checking the type of result_str
print("Type of result:", num_bool, type(num_bool))  # checking the type of num_bool
print("Type of result:", num_bool2, type(num_bool2))  # checking the type of num_bool2
# In this example, we explicitly convert the string "50" to an integer using int().