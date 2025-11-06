# DEFAULT ARGUMENTS:

def greet_user(name, greeting="hello"):
    return greeting + ", " + name + "!"
gretting1 = greet_user("Bob")
gretting2 = greet_user("Charlie", "Hi")
print(gretting1)
print(gretting2)