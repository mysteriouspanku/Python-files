## Accessing list elements
my_list = [10, 20, 30, 40, 50]
print(my_list[0])  # Output: 10
print(my_list[2])  # Output: 30
print(my_list[-1])  # Output: 50
## Modifying list elements
my_list[1] = 25
print(my_list)  # Output: [10, 25, 30, 40, 50]
## Adding elements to a list
my_list.append(60)
print(my_list)  # Output: [10, 25, 30, 40, 50, 60]
my_list.insert(2, 35)
print(my_list)  # Output: [10, 25, 35, 30, 40, 50, 60]
## Removing elements from a list
my_list.remove(25)
print(my_list)  # Output: [10, 35, 30, 40, 50, 60]
my_list.pop(1)
print(my_list)  # Output: [10, 30, 40, 50, 60]

my_list2=[70, 80, 90, 100 ]
my_list2.remove(90)
print(my_list2)  # Output: [70, 80, 100]

# difference bwtween remove() and pop(): The remove() method removes the first occurrence of a specified value from the list, while the pop() method removes an element at a specified index (or the last element if no index is provided) and returns that element. 

# removing a range of elements using del keyword

del my_list2[1:3]
print(my_list2)  # Output: [70, 100]

## List slicing
new_list = my_list[1:3]
print(new_list)  # Output: [30, 40]
print(my_list[:])  # Output: [10, 30, 40, 50, 60]
print(my_list[:2])   # Output: [10, 30]
print(my_list[2:])   # Output: [40, 50, 60]
print(my_list[-2])  # Output: 50
print(my_list[-3:-1])  # Output: [40, 50]
print(my_list) # Output: [10, 30, 40, 50, 60]
print(my_list[::2])  # Output: [10, 40, 60]
print(my_list[::-1])  # Output: [60, 50, 40, 30, 10]
print(len(my_list))  # Output: 5
print(30 in my_list)  # Output: True
print(50 in my_list)  # Output: False
print(my_list.count(30))  # Output: 1
print(my_list.index(40))  # Output: 2
print(my_list.sort())  # Output: None (sorts the list in place)
print(my_list)  # Output: [10, 30, 40, 50, 60]
print(my_list.reverse())  # Output: None (reverses the list in place)
print(my_list)  # Output: [60, 50, 40, 30, 10]
print(my_list.copy())  # Output: [60, 50, 40, 30, 10]
print(my_list.clear())  # Output: None (clears the list)
print(my_list)  # Output: []


## List concatenation
my_list = [10, 20, 30, 40, 50]
another_list = [60, 70, 80]
combined_list = my_list + another_list
print(combined_list)  # Output: [10, 20, 30, 40, 50, 60, 70, 80]
## List repetition
repeated_list = my_list * 2
print(repeated_list)  # Output: [10, 20, 30, 40, 50, 10, 20, 30, 40, 50]
## Iterating through a list
for item in my_list:
    print(item)
# Output:
# 10
# 20
# 30
# 40
# 50
## List comprehension
squared_list = [x**2 for x in my_list]
print(squared_list)  # Output: [100, 400, 900, 1600, 2500]
even_list = [x for x in my_list if (x/10) % 2 == 0]
print(even_list) # Output: [20, 40]
print(my_list)  # Output: [10, 20, 30, 40, 50]
print(len(my_list))  # Output: 5
print(min(my_list))  # Output: 10
print(max(my_list))  # Output: 50
print(sum(my_list))  # Output: 150
print(sorted(my_list))  # Output: [10, 20, 30, 40, 50]
print(sorted(my_list, reverse=True))  # Output: [50, 40, 30, 20, 10]
print(my_list)  # Output: [10, 20, 30, 40, 50]

# Differnce between sort() and sorted():The sort() method sorts a list in place, meaning it modifies the original list and does not return a new list. On the other hand, the sorted() function returns a new sorted list without modifying the original list. Here’s an example to illustrate the difference:
# my_list = [5, 2, 9, 1, 5, 6]
# # Using sort() method
# my_list.sort()
# print(my_list)  # Output: [1, 2, 5, 5, 6, 9]
# # Using sorted() function
# my_list = [5, 2, 9, 1, 5, 6]
# sorted_list = sorted(my_list)
# print(sorted_list)  # Output: [1, 2, 5, 5, 6, 9]
# print(my_list)  # Output: [5, 2, 9, 1, 5, 6] (original list remains unchanged)          


List can contain iterable objects like strings, tuples, and even other lists. This allows for the creation of nested lists, which can be useful for representing complex data structures. For example:      
nested_list = [1, 2, [3, 4], (5, 6), "Hello"]

print(nested_list)  # Output: [1, 2, [3, 4], (5, 6), 'Hello']
print(nested_list[2])  # Output: [3, 4]
print(nested_list[2][0])  # Output: 3

X= list(range(1, 11))
print(X)  # Output: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(list("Hello"))  # Output: ['H', 'e', 'l', 'l', 'o']
print(list((1, 2, 3)))  # Output: [1, 2, 3]
print(list({1: 'a', 2: 'b', 3: 'c'}))  # Output: [1, 2, 3] (keys of the dictionary)
print(list({1, 2, 3}))  # Output: [1, 2, 3] (order may vary due to the nature of sets)
print(list())  # Output: [] (creates an empty list)
print(list([1, 2, 3]))  # Output: [1, 2, 3] (creates a copy of the list)
#if we want to get the values of the dictionary instead of keys, we can use the values() method of the dictionary:
print(list({1: 'a', 2: 'b', 3: 'c'}.values()))  # Output: ['a', 'b', 'c'] (values of the dictionary)

d = {1: 'a', 2: 'b', 3: 'c'}
e= list(d.values())
print(e)  # Output: ['a', 'b', 'c']
