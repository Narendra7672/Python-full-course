# if elif else statement

"""the if-elfe-else statement is used when you want to check multiple conditions and execute
defferent blocks of code depending on which condition is true

if condition1:
     #codeblock
elif condition2:
    # code block
elif condition3:
    # code block
else:  
    # code block     """  


# example

marks = int(input("enter the marks:"))

if (marks >= 90):
    print("Great: A")
elif (marks >= 75):
    print("Great: B")
elif (marks >= 50):
    print("Great: c")
else:
    print("Great: fail")     

# example2

w = input("enter the w:")
t = input("enter the t:")
if (w == "sunny"):
    print("you can play with your cartoy.")
elif (w == "rainy"):
    print("you can play with your boat toy.")
elif (w == "snowy" and t == "night"):
    print("you can play with your teddy bear toy.")
else:
    print("you can play with your snowman toy.")                  