my_List = [10, 20, 30, 40, 50]
print(my_List.index(30))  # Output: 2
print(my_List.index(10))  # Output: 0
print(my_List.index(50))  # Output: 4  

# what if the item is not found in the list

print(my_List.index(60))  # Raises ValueError: 60 is not in list

# to find the index of an item that may not be in the list, you can use a try-except block:
try:
    index = my_List.index(60)
    print(f"Index of 60: {index}")
except ValueError:
    print("60 is not in the list")  # Output: 60 is not in the list     

# or use if statement to check for existence before calling index()
if 60 in my_List:
    index = my_List.index(60)
    print(f"Index of 60: {index}")
else:
    print("60 is not in the list")  # Output: 60 is not in the list 

# 
#  we can use .count() method to check if the item exists in the list
if my_List.count(60) > 0:
    index = my_List.index(60)
    print(f"Index of 60: {index}")