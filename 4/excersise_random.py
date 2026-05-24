import random

# Demonstrates random number generation, card shuffling, and a simple number-guessing game.

print(random.randint(1, 6))  # random integer from 1 to 6
print(random.random())  # random float between 0.0 and 1.0

cards = ["2", "3", "A", "J", "Q", "K", "A"]
random.shuffle(cards)  # shuffle the list in place
print(cards)

low = 1
high = 10
guesses = 0
number = random.randint(low, high)  # pick a random target number

while True:
    guess = int(input(f"Enter No. b/n {low} and {high}: "))
    guesses += 1
    if guess < number:
        print(f"{guess} is too low.")
    elif guess > number:
        print(f"{guess} is too high.")
    else:
        print(f"{guess} is correct")
        break

print(f"You took {guesses} guesses.")

