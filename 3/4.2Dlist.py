# 2D list is list made of lists
# Nested Loops to iterate over 2D lists

fruit = ["Apple", "Orange", "Kiwi"]
vegi = ["carrot", "Onion", "Beets"]
meat = ["Chicken", "Lamb", "Beef", "Fish"]

groceries = [fruit, vegi, meat]

print(fruit)
print(vegi)
print(meat)
print(groceries) # List of Lists
print(groceries[0]) # List of fruit at index 0
print(groceries[2]) # List of meat at index 2
print(groceries[1][2]) # List of element at list vegi and element of vegi index 2 

for item in groceries: 
    for food in item:
        print(food, end = " ")
    print()

#### Tuples #######


fruit = {"Apple", "Orange", "Kiwi"}
vegi = {"carrot", "Onion", "Beets"}
meat = {"Chicken", "Lamb", "Beef", "Fish"}

for item in groceries: 
    for food in item:
        print(food, end = " ")
    print()
