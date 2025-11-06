# in python , membership operators are used to test if a value is present in a sequence like a string, list, tuple, set, or dictionry.

# (in) return True if the value exists in the sequence  ex: 'a' in 'applle'
# (not in) return True if the value does not exist in the sequence   ex: 3 not in [1,2,4]


# string example
print('p' in 'python')
print('java' in 'python')

# list example
numbers = [1 , 2 , 3 , 4 , 5]
print(4 in numbers)
print(8 not in numbers)
print(3 not in numbers)

# dictionary example
my_dict = {'name': 'alice', 'age': 25}
print('name' in my_dict)
print('alice' in my_dict)



# tuple example
fruits = ("apple", "banana", "cherry")
print("apple" in fruits)
print("orange" not in fruits)
print("banana" not in fruits)

# set example
colors = {"red", "green", "blue"}
print("green" in colors)
print("yellow" not in colors)

# string example
text = "python programming"
print("pytho" in text)
print("java" not in text)