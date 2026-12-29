guests = [
    "isaac newton",
    "albert einstein",
    "Henry Ford",
    "Ferdinand Porsche"
    ]

letter = "would you like to come to dinner?"

for person , description in zip(guests, letter):
    print(f"Hello {person}, {letter}")

print(f"\n{guests[3]} can not make it!\n")

guests.remove("Ferdinand Porsche")
guests.append("Carl Benz")

for person , description in zip(guests, letter):
    print(f"Hello {person}, {letter}")

print("\nI found a bigger table!\n")

guests.insert(0, "Charles F. Kettering")
guests.insert(2, "Christian von Koenigsegg")
guests.append("Horiucio pagan")

for person , description in zip(guests, letter):
    print(f"Hello {person}, {letter}")

print("\nSorry everyone the tables are not ready so i can only invite 2 people!\n")

while len(guests) > 2:
    removed_guests = guests.pop()
    print(f"Sorry {removed_guests}, I can't invite you to dinner.")

for person , description in zip(guests, letter):
    print(f"\nHello {person}, {letter}")

people = len(guests)
print(f"There are {people} people coming")