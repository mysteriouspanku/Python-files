myList=[5, 2, 8, 1, 9, 4 ]
# print(sorted(myList))  # Output: [1, 2, 4, 5, 8, 9]
# print(sorted(myList, reverse=True))  # Output: [9, 8, 5, 4, 2, 1]
# print(myList)  # Output: [5, 2, 8, 1, 9, 4]

# myList.sort()
# print(myList)  # Output: [1, 2, 4, 5, 8, 9]
# myList.sort(reverse=True)
# print(myList)  # Output: [9, 8, 5, 4, 2, 1]

# The sorted() function returns a new sorted list without modifying the original list, while the sort() method sorts the list in place and returns None.  

but what if we want to sort a list of strings or a list of tuples? The sorted() function and sort() method can handle these cases as well.  

myList = ["banana", "apple", "cherry", "date"]
print(sorted(myList))  # Output: ['apple', 'banana', 'cherry', 'date']

def sort_by_length(s):
    return len(s)   

print(sorted(myList, key=sort_by_length))  # Output: ['date', 'apple', 'banana', 'cherry']
print(sorted(myList, key=lambda x: len(x)))  # Output: ['date', 'apple', 'banana', 'cherry']
print(sorted(myList, key=lambda x: x[0]))  # Output: ['apple', 'banana', 'cherry', 'date']
print(sorted(myList, key=lambda x: x[-1]))  # Output: ['banana', 'apple', 'date', 'cherry']


myList = [("Alice", 30), ("Bob", 25), ("Charlie", 35)]
def sort_by_second_element(t):
    return t[1] 

print(sorted(myList, key=sort_by_second_element))  # Output: [('Bob', 25), ('Alice', 30), ('Charlie', 35)]
print(sorted(myList, key=lambda x: x[1]))  # Output: [('Bob', 25), ('Alice', 30), ('Charlie', 35)]
print(sorted(myList, key=lambda x: x[0]))  # Output: [('Alice', 30), ('Bob', 25), ('Charlie', 35)]


print(myList)  # Output: [('Alice', 30), ('Bob', 25), ('Charlie', 35)]
print(myList.sort(key=lambda x: x[1]))  # Output: None (sorts the list in place)
print(myList)  # Output: [('Bob', 25), ('Alice', 30), ('Charlie', 35)]  

print(myList.sort(key=lambda x: x[0]))  # Output: None (sorts the list in place)
print(myList)  # Output: [('Alice', 30), ('Bob', 25), ('Charlie', 35)]  

print(myList.sort(key=lambda x: x[1], reverse=True))  # Output: None (sorts the list in place)
print(myList)  # Output: [('Charlie', 35), ('Alice', 30), ('Bob', 25)]

print(myList.sort(key=sort_by_second_element))  #Output: None (sorts the list in place)
print(myList)  # Output: [('Bob', 25), ('Alice', 30), ('Charlie', 35)]


#  we can also use the sorted() function to sort a list of dictionaries by a specific key. For example, if we have a list of dictionaries representing people with their names and ages, we can sort them by age like this:     


people = [
    {"name": "Alice", "age": 30},
    {"name": "Bob", "age": 25},
    {"name": "Charlie", "age": 35}
]


def sort_by_age(person):
    return person["age"]

print(sorted(people, key=sort_by_age))  # Output: [{'name': 'Bob', 'age': 25}, {'name': 'Alice', 'age': 30}, {'name': 'Charlie', 'age': 35}]

print(sorted(people, key=lambda person: person["age"]))  # Output: [{'name': 'Bob', 'age': 25}, {'name': 'Alice', 'age': 30}, {'name': 'Charlie', 'age': 35}]
print(sorted(people, key=lambda x: x["name"]))  # Output: [{'name': 'Alice', 'age': 30}, {'name': 'Bob', 'age': 25}, {'name': 'Charlie', 'age': 35}]



# lambda functions are often used as the key argument in sorting functions because they allow for concise and inline definition of the sorting criteria without the need to define a separate function. This can make the code more readable and easier to understand, especially when the sorting criteria is simple.

# lambda parameters: expression