Number= [1, 2, 3, 4, 5]
A, B, C, D, E = Number
print(A)  # Output: 1
print(B)  # Output: 2
print(C)  # Output: 3
print(D)  # Output: 4       
print(E)  # Output: 5
squared_numbers = [x**2 for x in my_list]
print(squared_numbers)  # Output: [100, 400, 900, 1600, 2500]       
my_list = [10, 20, 30, 40, 50]
first, second, *rest = my_list
print(first)   # Output: 10
print(second)  # Output: 20
print(rest)    # Output: [30, 40, 50]
*a, b, c = my_list
print(a)  # Output: [10, 20, 30]
print(b)  # Output: 40
print(c)  # Output: 50     
first, *middle, last = my_list
print(first)   # Output: 10
print(middle)  # Output: [20, 30, 40]
print(last)    # Output: 50
x, y, z = 1, 2, 3
print(x)  # Output: 1
print(y)  # Output: 2
print(z)  # Output: 3
x, y, z = [4, 5, 6]
print(x)  # Output: 4
print(y)  # Output: 5
print(z)  # Output: 6
x, y, z = (7, 8, 9)
print(x)  # Output: 7
print(y)  # Output: 8
print(z)  # Output: 9 
x, y, z = "abc"
print(x)  # Output: 'a'
print(y)  # Output: 'b'
print(z)  # Output: 'c'
x, y, z = range(3)
print(x)  # Output: 0
print(y)  # Output: 1
print(z)  # Output: 2
x, y, z = {10, 20, 30}
print(x)  # Output: 10
print(y)  # Output: 20
print(z)  # Output: 30

x, y, z = {'a': 1, 'b': 2, 'c': 3}
print(x)  # Output: 'a'
print(y)  # Output: 'b'
print(z)  # Output: 'c'

x, y, z = frozenset([100, 200, 300])
print(x)  # Output: 100
print(y)  # Output: 200
print(z)  # Output: 300
