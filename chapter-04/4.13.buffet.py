menu = ["pizza", "burger", "sushi", "brownies", "ice cream"]

for food in menu:
    print(food.title())

for food in menu[0:2]:
    print(f"\nWe have run out of {food}")

del menu[0]
del menu[1]

menu.insert(0, "hotdog")
menu.insert(1, "pasta")

print("\nSorry, here is our new list\n")

for food in menu:
    print(food.title())