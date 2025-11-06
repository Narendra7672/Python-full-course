# largest number
'''write a program that takes three numbers as input and finds the largest
among them using decision making statement'''



a = input("enter the numbers:")
x,y,z = a.split(",")
num1 = int(x)
num2 = int(y)
num3 = int(z)
grate = ""
if num1>num2:
    if num1>num3:
        grate = num1
    else:
        grate = num3
elif num2>num1:
    if num2>num3:
        grate = num2
    else:
        grate = num3 
elif num3>num1:
    if num3>num2:
        grate = num3
    else:
        grate = num1
print(grate)                                   
