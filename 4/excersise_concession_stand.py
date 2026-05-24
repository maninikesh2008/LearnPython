# Concession stand ordering program.
# Display the menu, accept selected items, and calculate the total.

menu = {"hotdog": 1.00, "pizza": 8.00, "soda": 2.20, "chips": 2.50, "candy": 4.00}

cart = []
total = 0

print("-------- MENU ---------")
for key, value in menu.items():
    print(f"{key}: ${value:.2f}")

print("----------------------")

while True:
    food = input("Select an item (q to quit): ").lower()
    if food == "q":
        break
    elif menu.get(food) is not None:
        cart.append(food)
    else:
        print("Item not found. Please choose a valid menu item.")

print("-- Your Order --")
for food in cart:
    total += menu.get(food)
    print(food, end=" ")

print(f"\nYour total is ${total:.2f}")


