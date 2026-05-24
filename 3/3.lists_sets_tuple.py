# Collections: single variables used to store multiple values.
#   list: [] — ordered and changeable; duplicates allowed.
#   set: {} — unordered, no guaranteed order; no duplicates.
#   tuple: () — ordered and immutable; duplicates allowed; faster for fixed data.
#   dictionary: mapping of keys to values (separate section).

fruits = ["Mango", "Apple", "Orange"]

print(fruits[1])  # Apple
print(fruits[0:3])  # first 3 elements or [:3]
print(fruits[::-1])  # reversed list
print(fruits[0:3:2])  # every other element

for fruit in fruits:  # iterate over items in the collection
    print(fruit)

print("Apple" in fruits)
fruits[1] = "PineApple"  # Apple is replaced by PineApple
print("Apple" in fruits)

fruits.append("CHerry")
print(fruits)
fruits.sort()
print(fruits)
fruits.reverse()
print(fruits)
print(len(fruits))
print(fruits.count("Orange"))

fruits.append("Orange")  # appending duplicates is allowed in lists
print(fruits)
fruits.append("Berry")  # append adds item to the end
print(fruits)
fruits.insert(1, "Kiwi")  # insert at index 1
print(fruits)
# List all the attributes for collections
# print(dir(fruits))
# print(help(fruits))



####### SETS #########


fruits_s = {"Mango", "Apple", "Orange", "Pineapple", "Apple"}  # sets eliminate duplicates, Apple appears once

print(fruits_s)

fruits_s.add("Kiwi")  # add an element (no specific order)
print(fruits_s)

fruits_s.remove("Apple")  # remove a specific element
print(fruits_s)

fruits_s.pop()  # remove and return an arbitrary element
print(fruits_s)  # one random element removed
for fruit in fruits_s:
    print(fruit)

####### Tuple (ordered and immutable) ########

fruits_t = ("Mango", "Apple", "Orange")

print(len(fruits_t))

print(fruits_t.count("Apple"))

for fruit in fruits_t:
    print(fruit)