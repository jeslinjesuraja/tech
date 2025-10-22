monthly_rainfall = (120, 150, 120, 180, 120, 90, 110, 130, 100, 140, 120, 160)
#Total annual rainfall
total_rainfall = sum(monthly_rainfall)
print("annual",total_rainfall)

#Average monthly rainfall
average_rainfall = total_rainfall/len(monthly_rainfall)
print("Average monthly rainfall:",average_rainfall)

#exactly 120 rainfall
count=0
for i in monthly_rainfall:
    if i==120:
        count=count+1
print(count) 
#Highest and lowest rainfall
print("Highest rainfall:", max(monthly_rainfall))
print("Lowest rainfall:", min(monthly_rainfall))
