import random

# Simple Rock-Paper-Scissors game.
# The player chooses an option and the computer selects one at random.
options = ("rock", "paper", "scissors")

running = True

while running:
    player = None
    computer = random.choice(options)  # computer randomly chooses one of the options

    while player not in options:
        player = input("Enter a choice (rock, paper, scissors): ")

    print(f"Player: {player}")
    print(f"Computer: {computer}")

    # Determine the winner.
    if player == computer:
        print("Tie")
    elif player == "rock" and computer == "scissors":
        print("You Win")
    elif player == "paper" and computer == "rock":
        print("You Win")
    elif player == "scissors" and computer == "paper":
        print("You Win")
    else:
        print("You Lose")

    # Ask whether to play again.
    if not input("Play Again y/n: ").lower() == "y":
        running = False