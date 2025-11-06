# input functions
   

# 1> string input()

'''name = input("enter the name: ")
print("my name is:",name) 

num = input("enter the num: ")
print(type(num))

# # 2> intiger input()

num = int(input("enter the num:"))
print("given the numbers is:",num)


num = int(input("enter the number:"))
print(type(num))

name = input()
num = int(name)
print("converted type",type(num))


# 3> float input()

num = float(input("enter the num:"))
print(num)

num = float(input("enter the value"))
print(type(num))


num = float(input("enter the num:"))
print(format(num, ".2f"))

num = 12.34567
print(format(num, ".2f"))  # Output: 12.35 '''

inp = input("enter the name and age ")
Name,age = inp.split(",")
print("Name:",Name, ",age:",age,sep=" ")

x,y = input("enter the name and age:").split(",")
print(f"Name: {x},age: {y} years")


n = input("Enter the a,b values:")
a, b = map(int,n.split(","))
print(a,b)
