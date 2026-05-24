# Iterable = An Object/collection that can return its elements one at a time, allowing to be iterable over in a loop
# Eg: List of numbers, lists are considered iterable can be used in for loop
#                       Tuples are considered iterable
#                       Sets are considered iterable, cannot change order
#                       string are considered iterable
#                       dictionay are considered iterable
numbers = [1,2,3,4,5]
for number in numbers:
    print(number, end="-")

for number in reversed(numbers):
    print(number, end=" ")

numbers = (1,2,3,4,5)
for number in reversed(numbers):
    print(number, end=" ")

fruits={"apple", "orange", "banana"}

for fruit in fruits:  # sets are not reversable
    print(fruit, end=" ")

name = "John Wick II"
for char in name:
    print(char, end=" ")
for char in reversed(name):
    print(char, end=" ")

my_dict = {"A": 1, "B": 2, "C": 3}
for key in my_dict:
    print(key)
for value in my_dict.values():
    print(value)

for key, value in my_dict.items():
    print(key,value)