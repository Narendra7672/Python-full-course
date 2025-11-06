# if statement:
'''
a = int(input())
b = int(input())
c = int(input())

if (a + b == c):
    print("add of the two var")
if (a - b == c):
    print("sub of the two var")
if (a * b == c):
    print("mul of the two var")
if (a / b == c):
    print("div of the two var")
if (a + b < c):
    if (a + b > c):
        print("big value")    




x = 10
y = 7
z = 20

# Example 1: Simple comparison
if x + y > z:
    print("x + y is greater than z")

# Example 2: Multiplication check
if x * y < z:
    print("x * y is less than z")

# Example 3: Modulus condition
if z % x == y:
    print("Remainder equals y")

# Example 4: Division check
if z / y == x - 3:
    print("z divided by y equals x - 3")

# Example 5: Power equation
if x**2 + y**2 == z:
    print("Pythagorean match found!")

# Example 6: Mixed arithmetic
if (x + z) - (y * 2) > 5:
    print("Complex equation is true") 

 # Write an if statement to check if the sum of two numbers is greater than 50.

a = int(input("Enter the a value:"))
b = int(input("Enter the b value:"))
sum = a + b
if sum > 50:
 print("add of two var in greater than 50")

sum = a - b
if sum > 50:
 print("sub of two var in greater than 50")

sum = a * b
if sum > 50:
 print("mul of two var in greater than 50")

sum = a / b
if sum > 50:
 print("div of two var in greater than 50") 

# Check if the square of a number is equal to another number.

a = int(input("Enter the a value:"))
b = int(input("Enter the b value:"))
sum = a ** 2
if (sum == b):
    print("equal")
print(sum)    '''

# Write an if statement to check if the product of three numbers is less than 100

a = int(input("enter a value:"))
b = int(input("enter b value:"))
c = int(input("enter c value:"))
sum = a*b*c
if (sum<100):
    print("less then 100")
print(sum)