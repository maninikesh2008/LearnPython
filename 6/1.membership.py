# Membership Operators - Used to test whether a value or varaible is found in a sequence 
#                       (strings, list. tuple, set ot dictionary)
#                       IN or NOT IN

word = "APPLE"

letter= input("Guess a letter in word:")

if letter in word:
    print(f"There is a {letter}")
else:
    print(f" Not found {letter}")
primes = (2,3,5,7)

num = int(input("Guess a number from 1 to 10: "))

if num not in primes:
    print(f"{num} is not a prime:")
else:
    print(f"{num} is a prime:")

students = ("John", "Wick", "III")

student = input("Enter a student: ")
if student not in students:
    print(f"{student} not found:")
else:
    print(f"{student} found:")


grades = {"John": "A", "Wick": "C", "III": "A"}
student = input("Enter a student: ")

if student in grades:
    print(f"{student} has a grade{grades[student]}")
else:
    print(f"{student} not found:")

email = "johnwickiii@gmail.com"
if "@" in email and "." in email:
    print("valid email")
else:
    print("invalid")