# 1>  Changing case

text = "hello world"
print(text.upper())   # "HELLO WORLD"
print(text.lower())   # "hello world"
print(text.title())   # "Hello World"
print(text.capitalize())  # "Hello world"
print(text.swapcase())    # "HELLO WORLD"

# 2> searching
text = "Python programming"
print(text.find("gram"))    # 10 (first index)
print(text.rfind("o"))      # 11 (last index of "o")
print(text.index("Python")) # 0 (raises error if not found)
print("Python" in text)     # True
print("Java" not in text)   # True

# 3> replacing 
text = "I like Java"
print(text.replace("Java", "Python"))  # "I like Python"

# 4> splitting and joining
text = "apple,banana,cherry"
print(text.split(","))   # ['apple', 'banana', 'cherry']

words = ['Python', 'is', 'fun']
print(" ".join(words))   # "Python is fun"

# 5>  stripping
text = "   hello world   "
print(text.strip())   # "hello world"
print(text.lstrip())  # "hello world   "
print(text.rstrip())  # "   hello world"

# 6> checking content
text = "Python3"
print(text.isalpha())   # False (contains a digit)
print("Python".isalpha())  # True
print("123".isdigit())  # True
print("abc123".isalnum())  # True
print("python".islower())  # True
print("HELLO".isupper())   # True
print("   ".isspace())     # True

# 7>  formating
name = "Narendra"
age = 22
print("My name is {} and I am {} years old".format(name, age))
print(f"My name is {name} and I am {age} years old")  # f-string

# 8>  counting
text = "banana"
print(text.count("a"))  # 3

# 9>  checking start/end
text = "Hello World"
print(text.startswith("Hello"))  # True
print(text.endswith("World"))    # True

# 10> others
print("42".zfill(5))     # "00042"
print("apple".center(10, "-"))  # "--apple---"
print("apple".ljust(10, "."))   # "apple....."
print("apple".rjust(10, "."))   # ".....apple"
