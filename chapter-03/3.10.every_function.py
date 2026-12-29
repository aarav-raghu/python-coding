transportation = [
    "r8",
    "M4",
    "Black Series GT",
    "GT3 RS",
    "LFA",
    "Chiron",
    "Jesko"
    ]

print(transportation)

print(transportation[0])
print(transportation[-1])
print(f"My favourite car is {transportation[0].title()}!")

transportation.append("Hellcat")
transportation.insert(3, "458 Pista")
print(transportation)
transportation.pop()
del transportation[1]
transportation.remove("Black Series GT") 
print(transportation)

print(sorted(transportation))
print(transportation)
reversed = sorted(transportation, reverse=True)
print(reversed)
print(transportation)
transportation.reverse()
print(transportation)
transportation.reverse()
print(transportation)
transportation.sort()
print(transportation)
transportation.sort(reverse=True)
print(transportation)
print(len(transportation))