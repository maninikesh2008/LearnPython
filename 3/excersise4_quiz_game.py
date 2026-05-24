questions = (
    "How many sides in a square?",
    "How many equal sides does a rectangle have?",
    "What is the 4th alphabet?",
)  # tuple of questions

options = (
    ("A. 1", "B. 2", "C. 3", "D. 4"),
    ("A. 1", "B. 2", "C. 3", "D. 4"),
    ("A. A", "B. B", "C. C", "D. D"),
)

answers = ("D", "B", "D")
guesses = []
score = 0
question_num = 0

for question in questions:
    print("----- Please answer -----")
    print(question)

    for option in options[question_num]:
        print(option)

    guess = input("Enter your answer: ").upper()
    guesses.append(guess)
    if guess == answers[question_num]:
        score += 1
        print("CORRECT")
    else:
        print("INCORRECT")
    question_num += 1

total = len(questions)

print("YOUR SCORE ---- RESULTS")
print(f"Your score is: {score}/{total}")