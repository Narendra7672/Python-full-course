# simple calculator program:

num1 = int(input("enter the num1 value:"))
num2 = int(input("enter the num2 value:"))
operator = input("enter the operator:")

if(operator == "+"):
    print(f"addition of the two numbers{num1+num2}")
elif(operator == "-"):
    print(f"subtraction of the two numbers{num1-num2}")
elif(operator == "*"):
    print(f"multiple of the two numbers{num1*num2} ")
elif(operator == "/"):
    print(f"division by the two numbers{num1/num2}")
else:
    print("Not Valid operator")                