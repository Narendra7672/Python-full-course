# Nested if statement
""" A nested statement means writing an if statement inside another if or elif statement block.
it's useful when youn want to check a condition only if a previos condition is true

if condition1:
      if condition:
          # block of code
      else:
           # block of code
else:
     # block of code                                       """

# example1

age = int(input("enter the age:"))
citizen = True
if (age >= 19):
    print("Eligible to vote")

    if citizen:
        print("Eligible for driving license too")
    else:
        print("Not eligible for driving license")
else:
    print("Not eligible to vote")            