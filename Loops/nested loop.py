# Nested loop:
'''Nested loops refer to the situation where one loop is placed inside another loop.
this allows you to execute a set of instructions repeatedly.
Syntax:
for outer_var in outer_sequence:
     # code block for outer loop
    for inner_var in inner_sequence:
          # code block for inner loop:  '''

# Example 1: multiplication table

for i in range(1,6):
    for j in range(1,11):
        print(f"{i}*{j}={i*j}")


# Example 2: pattern printing (stars)

for i in range(5):
    for j in range(5):
        print("*", end=" ")
    print() 



# Example 3:
                    

rows = 5
for i in range(rows):
    for j in range(i+1):
        print("*", end=" ")
    print()    


'''
*
* *
* * *
* * * *
* * * * *  '''

# Example 4:

for i in range(1,5):
    for j in range(1,6):
        print(f"{i*j}", end="\t")
    print()    



import calendar
year = int(input("Enter year:"))
month =int(input("Enter month:"))
print(calendar.month(year,month))
