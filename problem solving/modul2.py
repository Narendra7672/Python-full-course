a = int(input("give a: "))
b = int(input("give b: "))
c = int(input("give c: "))

d = (b**2-4*a*c)
root1 = ((-b + (d**(0.5)))/2*a)
root2 = ((-b - (d**(0.5)))/2*a)
print(f"roots:({root1},{root2})")