import random

# Dice roller that prints ASCII art for each die and computes the total.
print("\u25CF \u250C \u2500 \u2510 \u2502 \u2514 \u2518")

dice_art = {
    1: ("┌─────────┐",
        "│         │",
        "│    ●    │",
        "│         │",
        "└─────────┘"),
    2: ("┌─────────┐",
        "│  ●      │",
        "│         │",
        "│      ●  │",
        "└─────────┘"),
    3: ("┌─────────┐",
        "│  ●      │",
        "│    ●    │",
        "│      ●  │",
        "└─────────┘"),
    4: ("┌─────────┐",
        "│  ●   ●  │",
        "│         │",
        "│  ●   ●  │",
        "└─────────┘"),
    5: ("┌─────────┐",
        "│  ●   ●  │",
        "│    ●    │",
        "│  ●   ●  │",
        "└─────────┘"),
    6: ("┌─────────┐",
        "│  ●   ●  │",
        "│  ●   ●  │",
        "│  ●   ●  │",
        "└─────────┘")
}

# Build the list of rolled values.
dice = []
total = 0
num_of_dice = int(input("How many dice? : "))

for die in range(num_of_dice):
    dice.append(random.randint(1, 6))

# Print the ASCII art for each die.
for die in range(num_of_dice):
    for line in dice_art.get(dice[die]):
        print(line)

# Sum the dice values.
for die in dice:
    total += die

print(f"Total: {total}")