# Shopping cart program: collect food items and their prices, then show the total.

foods = []
prices = []
total = 0

while True:
    food = input("Enter a food to buy (q to quit): ")
    if food.lower() == "q":
        break
    else:
        price = float(input(f"Enter price of {food}: $"))  # get the price for the selected food
        foods.append(food)
        prices.append(price)

print("-- Your Cart --")

for food in foods:
    print(food, end=" ")

# Calculate the total cost.
for price in prices:
    total = total + price
print(f"\nYour total is: {total:.2f}")