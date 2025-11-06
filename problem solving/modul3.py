# swep the values of two variables without using a tempavary varibles

a = int(input("Given a:"))
b = int(input("Given b:"))
temp = b
b = a
a = temp
print(f"Value of a:{a}")
print(f"Value of b:{b}")

print("value of a:",b,sep="")
print("value of b:",a,sep="")


#example2
a = int(input("Given a:"))
b = int(input("Given b:"))
b = b+a
a = b-a
b = b-a
print(f"Value of a: {a}")
print(f"Value of b: {b}")
