# page 36 3.1 names

names = ["Brother", "Mother", "Father"]
print(names[0]) 
print(names[1]) 
print(names[2]) 

# 3.2 greeting
print(f"Hello {names[0]} how are you")
print(f"Hello {names[1]} how are you")
print(f"Hello {names[2]} how are you")

# 3.3 your own list
transportation = ["R8","M4","Black Series GT","GT3 RS","LFA","Chiron","Jesko",]

descriptions = ["is one of my favourite cars","is addicting to drive","looks good","is fast on a track","is one of the best sounding cars","is really fast","is very advanced",]

for car , description in zip(transportation, descriptions):
  print(f"The {car} {description}")