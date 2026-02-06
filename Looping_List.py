New_List = [x * 2 for x in range(5)]
print(New_List)  # Output: [0, 2, 4, 6, 8] 

for item in New_List:
    print(item)
# Output:
# 0
# 2
# 4
# 6
# 8

for index in range(len(New_List)):
    print(f"Index {index}: {New_List[index]}")
# Output:
# Index 0: 0
# Index 1: 2
# Index 2: 4
# Index 3: 6
# Index 4: 8

for i in enumerate(New_List):
    print(i)
# Output:   
# (0, 0)
# (1, 2)
# (2, 4)
# (3, 6)
# (4, 8)

for i in enumerate(New_List):
    print(f"{i[0]}: {i[1]}")
# Output:
# 0: 0
# 1: 2
# 2: 4
# 3: 6
# 4: 8

# i, value = unpacking the tuple returned by enumerate

for i, value in enumerate(New_List):
    print(f"Index {i}: {value}")
# Output:
# Index 0: 0
# Index 1: 2
# Index 2: 4
# Index 3: 6
# Index 4: 8

for value in reversed(New_List):
    print(value)
# Output:
# 8
# 6
# 4
# 2
# 0

print (New_List)  # Output: [0, 2, 4, 6, 8]

