# A lambda function is a small anonymous function written in one line. It can take multiple arguments but has only one expression.

# SYNTAX: lambda arguments: expression

# Normal Function
def add(x, y):
    return x + y

lambda_add = lambda x, y: x + y

print(add(2, 3))          # Output: 5
print(lambda_add(2, 3))   # Output: 5




# ............................

square = lambda x: x * x
print(square(5))  # Output: 25

is_even = lambda x: x % 2 == 0
print(is_even(10))  # True

max_of_two = lambda a, b: a if a > b else b
print(max_of_two(10, 20))  # 20





# ............................



# map() applies a function to every element of a list.

# Mapping without lambda

nums = [1, 2, 3, 4, 5]

def square_num(x):
    return x * x


squared_nums1 = list(map(square_num, nums))
print(squared_nums1)  # Output: [1, 4, 9, 16, 25]    


# Mapping with lambda

nums = [1, 2, 3, 4, 5]
squared_nums = list(map(lambda x: x * x, nums))
print(squared_nums)  # Output: [1, 4, 9, 16, 25]    





# ............................

# filter() filters elements from a list based on a condition.   

# Filtering without lambda

nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
def is_even_num(x):
    return x % 2 == 0   

even_nums1 = list(filter(is_even_num, nums))
print(even_nums1)  # Output: [2, 4, 6, 8, 10]

# Filtering with lambda

even_nums2= filter(lambda x: x%2 == 0, nums)
print(list(even_nums2))  # Output: [2, 4, 6, 8, 10]


# ............................

even_nums3 = list(map(lambda x: x%2 == 0, nums))
print(even_nums3)  # Output: [False, True, False, True, False, True, False, True, False, True]  



# Difference between map() and filter(): The map() function applies a given function to each item of an iterable and returns a list of the results. 
# The filter() function, on the other hand, constructs a list from those elements of the iterable for which the function returns true. In other words, map() transforms each element, while filter() selects elements based on a condition.





# .............................
# Function with two parameters
def add(a, b):
    return a + b

a = [1, 2, 3]
b = [4, 5, 6]

result = list(map(add, a, b))
print(result)   # [5, 7, 9]

Same using lambda
a = [1, 2, 3]
b = [4, 5, 6]

result = list(map(lambda x, y: x + y, a, b))
print(result)   # [5, 7, 9]


#.............................

Stops at shortest iterable
a = [1, 2, 3, 4]
b = [10, 20]

result = list(map(lambda x, y: x + y, a, b))
print(result)   # [11, 22]


#.............................

Reduce without lambda

from functools import reduce
nums = [1, 2, 3, 4, 5]
def multiply(x, y):
    return x * y    
product1 = reduce(multiply, nums)
print(product1)  # Output: 120  

# Reduce with lambda
product2 = reduce(lambda x,y: x*y, nums)
print(product2)  # Output: 120


reduce(lambda x, y: x if x > y else y, nums)  # Output: 5 (finds the maximum element in the list)


# what is reduce():  It applies a specified function cumulatively to the items of an iterable, from left to right, reducing the iterable to a single value. For example, if you have a list of numbers and you want to find their product, you can use reduce() with a multiplication function.



# .............................

# LAMBDA WITH SORTING

My_List = ["banana", "apple", "cherry", "date"]
print(sorted(My_List, key= lambda x: len(x)))  # Output: ['date', 'apple', 'banana', 'cherry']


data = [(1, 3), (4, 1), (2, 2)]
sorted_data = sorted(data, key=lambda x: x[1])
print(sorted_data)  # Output: [(4, 1), (2, 2), (1, 3)]

data.sort(key=lambda x: x[0])
print(data)  # Output: [(1, 3), (2, 2), (4, 1)] (sorted in place by the first element of the tuples)



# LAMBDA WITH DICTIONARIES

marks = {"A": 90, "B": 70, "C": 85}

# sorted_marks = sorted(marks.items(), key=lambda x: x[1], reverse=True)
# print(sorted_marks)  # Output: [('A', 90), ('C', 85), ('B', 70)] (sorted by values in descending order)     
def sort_by_marks(item):
    return item[1]

sorted_marks1 = sorted(marks.items(), key=sort_by_marks)        
print(sorted_marks1)  # Output: [('B', 70), ('C', 85), ('A', 90)] (sorted by values in ascending order)


sorted_marks = sorted(marks.items(), key=lambda x: x[1], reverse=True)
print(sorted_marks)  # Output: [('A', 90), ('C', 85), ('B', 70)] (sorted by values in descending order) 