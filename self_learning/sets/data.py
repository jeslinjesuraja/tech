rainfall_data = {120, 150, 180, 120, 90, 110, 130}
#1.total data count
print(len(rainfall_data))
#2.immutable
#rainfall_data[0]
#type error
#3.Check if 150 is present
if 150 in rainfall_data:
    print("Yes")
else:
    print("No")
#4.Convert set to list
rainfall_list = list(rainfall_data)
print("Set as list:", rainfall_list)

#5.Print every rainfall value by traversing
print("Traversing rainfall_data:")
for i in rainfall_data:
    print(i)

#6.Remove the value 120
rainfall_data.discard(120)  
print("After removing 120:", rainfall_data)

#7.Add the value 110
# because set does not have a duplicate value
rainfall_data.add(110) 
print("After adding 110:", rainfall_data)

