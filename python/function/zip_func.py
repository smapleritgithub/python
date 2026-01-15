# The zip() function in Python is used to combine multiple iterables (like lists, tuples, strings, etc.) 
# element by element into a single iterable of tuples.

#They have to have the list with same element.

#!st method.
# names = ["Ram", "Shyam", "Hari"]
# marks = [80, 75, 90]

# result = zip(names, marks)

# print(list(result))




# #2 Method
# a = [1, 2, 3]
# b = [10, 20]

# print(list(zip(a, b)))


# Using zip() with Loop

names = ["A", "B", "C"]
ages = [20, 22, 24]

for name, age in zip(names, ages):
    print(name, "is", age, "years old")
    
    
