# Area of a circle:

def area(r):
    redius = 3.14 * (r**2)
    return redius
results = area(2)
print(results)



def area(r = 2):
    redius = 3.14 * (r**2)
    return redius
results = area(2)
print(results)

# use default argument:

def area(r = 2):
    redius = 3.14 * (r**2)
    return redius
results = area()
print(results)