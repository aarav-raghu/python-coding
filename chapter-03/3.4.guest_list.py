guests = [
    "isaac newton",
    "albert einstein",
    "Henry Ford",
    "Ferdinand Porsche"
    ]

letter = "would you like to come to dinner?"

for person , description in zip(guests, letter):
  print(f"Hello {person}, {letter}")