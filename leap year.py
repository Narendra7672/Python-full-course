# LEAP YEAR PROGRAM

# example 1

year = int(input("Enter the year:"))
if (year % 400 == 0) or (year % 4 == 0):
    print("It's a leap year")
elif (year % 100 != 0):
    print("It's not yeap year")    
else:
    print("enter valid year!")    

# example 2

year = int(input("Enter a year:"))
if (year%400==0)or(year%4==0)and(year%100!=0):
    print("It's a leap year.")
else:
    print("It's Not a leap year.")    



# example 3

year = int(input("Enter a year:"))
leap = False
if (year%400==0)or(year%4==0)and(year%100!=0):
    leap=True
else:
    leap=False    

print(leap)
