# Nested loop: a loop inside another loop (outer and inner loops).
# Can be any combination of for or while loops.

for x in range(1,10):
    for y in range(1,9):
        print(y , end="")
    print()

# Print a grid of symbols using nested loops

rows = int(input("Enter number of rows: "))
columns = int(input("Enter number of columns: "))
symbol = input("Enter a symbol to use: ")

for x in range(rows):
    for y in range(columns):
        print(symbol , end="")
    print()