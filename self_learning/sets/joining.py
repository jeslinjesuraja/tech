# # Given sets
rainfall_chennai = {120, 140, 160, 180}
rainfall_madurai = {110, 130, 150, 180}
rainfall_coimbatore = {100, 120, 180, 200}

# #1.All unique rainfall measurements for Chennai and Madurai
union_chennai_madurai = rainfall_chennai.union(rainfall_madurai)
print( union_chennai_madurai)

# #2.Merge all three readings using update() and union()
all_rainfall_union = rainfall_chennai.union(rainfall_madurai,rainfall_coimbatore)
print(all_rainfall_union)
# #update
rainfall_chennai.update(rainfall_coimbatore,rainfall_madurai)
print(rainfall_chennai)

# #3.Common rainfall 
common_rainfall = rainfall_chennai & rainfall_madurai & rainfall_coimbatore
print("Common rainfall:", common_rainfall)

# #4.Unique Chennai rainfall
unique_chennai = rainfall_chennai.difference(rainfall_madurai, rainfall_coimbatore)
print("Unique Chennai rainfall:", unique_chennai)

unique_chennai = rainfall_chennai - rainfall_madurai - rainfall_coimbatore
print("Unique Chennai rainfall:", unique_chennai)



# #5.Rainfall in at least two cities
at_least_two = (rainfall_chennai & rainfall_madurai)|(rainfall_chennai & rainfall_coimbatore) | (rainfall_madurai & rainfall_coimbatore)
print("Rainfall in at least two cities:", at_least_two)

# #6.Increase every rainfall value by 10
increased_rainfall = {i + 10 for i in all_rainfall_union}
print("Rainfall increased by 10:", increased_rainfall)

# #delete
del(rainfall_coimbatore)

# #clear
rainfall_chennai.clear()
