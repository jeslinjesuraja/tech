fruits = ("apple", "banana", "cherry", "mango", "banana")
 #1.length
print(len(fruits)) 
 #2.banana
print(fruits.index("banana"))
 #3.modify
# tuples are immutable
 #4.transform into list
fruits_list = list(fruits)
fruits_list[2] = "grape"
fruits = tuple(fruits_list)
print(fruits)
