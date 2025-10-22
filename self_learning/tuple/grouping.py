colors = ("red", "green", "blue")
shapes = ("circle", "square", "triangle")
#Combine
art = colors + shapes
print(art)
# repeat
repeat=colors*3
print(repeat)
#middle element
middle_index = len(art) // 2
print(art[middle_index])
print(middle_index)
#add element
art = art + ("Diamond",)
print(art)
#Verify
if "square" in art:
    print("Yes, 'square' is in the art tuple.")
else:
    print("No, 'square' is not in the art tuple.")