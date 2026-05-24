# 2D list: a list made of lists.
# Use nested loops to iterate over 2D lists.

fruit = ["Apple", "Orange", "Kiwi"]
vegi = ["carrot", "Onion", "Beets"]
meat = ["Chicken", "Lamb", "Beef", "Fish"]

groceries = [fruit, vegi, meat]

print(fruit)
print(vegi)
print(meat)
print(groceries)  # list of lists
print(groceries[0])  # list of fruit at index 0
print(groceries[2])  # list of meat at index 2
print(groceries[1][2])  # element at vegi[2]

for item in groceries: 
    for food in item:
        print(food, end = " ")
    print()

#### Sets #######
# A set is an unordered collection of unique items.
fruit = {"Apple", "Orange", "Kiwi"}
vegi = {"carrot", "Onion", "Beets"}
meat = {"Chicken", "Lamb", "Beef", "Fish"}

# Although groceries still holds the old list of lists, the set examples show how unique items can be stored.
for item in groceries:
    for food in item:
        print(food, end = " ")
    print()
