# String Indexing - accessing elements of a string using their index    
# Positive Index - Counting from the start of the string (0, 1, 2, ...)
# Negative Index - Counting from the end of the string (-1, -2, -3
# Example of string indexing
text = "Hello, World!"
length = len(text)
print("Length of the string:", length)  # 13
print("First character (positive index):", text[0])  # H
print("Seventh character (positive index):", text[6])  # W
print("Last character (negative index):", text[-1])  # !
print("Second to last character (negative index):", text[-2])  # d
print("First 3 characters:", text[0:4])  # Hel or text[:3] for the same result
print("Characters from index 7 to the end:", text[7:13])  # World! or text[7:] for the same result
print("Characters from index 7 to the end:", text[7:])  # World! or text[7:] for the same result
print("Characters from index 7 to the end:", text[7:length])  # World! or text[7:] for the same result