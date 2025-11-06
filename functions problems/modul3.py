# find root values:


def calculateRoots(a, b, c):
    d = (b**2-4*a*c)
    root1 = ((-b + (d**0.5))/(2*a))
    root2 = ((-b - (d**0.5))/(2*a))
    print(f"Roots:({root1},{root2})")
x = int(input("Enter the a value:"))    
y = int(input("Enter the b value:"))    
z = int(input("Enter the c value:"))  
calculateRoots(x, y, z)  