import random

# Hangman game: guess the randomly chosen animal name one letter at a time.
# Each wrong guess advances the hangman drawing until the player loses.

hangman_art = {0: ("   ",
                                   "   ",
                                   "   "),
                             1: (" o ",
                                   "   ",
                                   "   "),
                             2: (" o ",
                                   " | ",
                                   "   "),
                             3: (" o ",
                                   "/| ",
                                   "   "),
                             4: (" o ",
                                  "/|\\",
                                   "   "),
                              5: (" o ",
                                   "/|\\",
                                   "/  "),
                              6: (" o ",
                                   "/|\\",
                                   "/ \\")}
words = ("aardvark", "alligator", "alpaca", "ant", "anteater", "antelope", "ape", "armadillo", "baboon", "badger", "mink", "swan", "tapir", "tarsier", "termite", "tiger", "toad", "trout", "turkey", "turtle", "viper", "vulture", "wallaby", "walrus", "wasp", "weasel", "whale", "wildcat", "wolf", "wolverine", "wombat", "woodcock", "woodpecker", "worm", "wren", "yak", "zebra")
# print(len(words))
# answer = random.choice(words)
# print(answer)

# art = random.choice(hangman_art)
# print(art)

def display_man(wrong_guess):
    """Show the hangman drawing for the current wrong guess count."""
    print("**********")
    for line in hangman_art[wrong_guess]:
        print(line)
    print("**********")


def display_hint(hint):
    """Show the current word progress with blanks and guessed letters."""
    print(" ".join(hint))


def display_answer(answer):
    """Show the correct answer word when the game ends."""
    print("The answer was:", "".join(answer))


def main():
    answer = random.choice(words)
    hint = ["_"] * len(answer)
    #print(answer, hint)
    wrong_guess = 0 
    guess_letters = set()
    is_running = True

    while is_running:
        display_man(wrong_guess)
        display_hint(hint)
        #display_answer(answer)
        guess = input("Enter a Letter").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Invalid input. Please enter a single letter.")
            continue

        if guess in guess_letters:
            print(f"{guess} has already been guessed.")
            continue

        guess_letters.add(guess)

        if guess in answer:
            for a in range(len(answer)):
                if answer[a] == guess:
                    hint[a] = guess
        else:
            wrong_guess += 1

        if "_" not in hint:
            print("You win!")
            print("".join(hint))
            is_running = False
        elif wrong_guess >= len(hangman_art) - 1:
            display_man(wrong_guess)
            display_answer(answer)
            print("You lose.")
            is_running = False

if __name__=='__main__':
    main()