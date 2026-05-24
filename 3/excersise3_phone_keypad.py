# 2D tuple representation of a phone keypad.
# Each inner tuple is a row on the keypad.
num_pad = (
    (1, 2, 3),
    (4, 5, 6),
    (7, 8, 9),
    ("*", 0, "#")
)

# Print the keypad layout row by row.
for row in num_pad:
    for num in row:
        print(num, end=" ")
    print()
