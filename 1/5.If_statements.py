# In Python, an if statement executes a block of code only if a condition is met.
# It is a fundamental control-flow structure: if, elif, else.
import datetime  # import datetime to work with dates and times
current_year = datetime.datetime.now().year  # get the current year

age = int(input("Enter your age: "))  # take user input for age and convert to int
if age >= 18:  # check if the age is 18 or older
    print("You are an adult.")
elif age >= 13:  # check if the age is at least 13
    print("You are a teenager.")
else:  # age below 13
    print("You are a child.")

birth_year = int(input("Enter your birth year: "))
# Determine generational cohort based on birth year
if birth_year < 1946:
    print("You are from the Silent Generation.")
elif 1946 <= birth_year < 1965:
    print("You are a Baby Boomer.")
elif 1965 <= birth_year < 1981:
    print("You are from Generation X.")
elif 1981 <= birth_year < 1997:
    print("You are a Millennial.")
elif 1997 <= birth_year < 2013:
    print("You are from Generation Z.")
else:
    print("You are from Generation Alpha.")