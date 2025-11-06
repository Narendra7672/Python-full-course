''' A for loop is a way to repeat a bock of code for each item in a collection (like a list,tuple,or string)
 or for a specific range of numbers 
 
 syntax:
 for variable in range(start,stop,step):
    # code block to be executed repeatedly'''



# Example 1:
c = 10
for i in range(0,c):
    print("candies are available in the box!")



# for loop for sequence 


# Example 2:
# 
message = "Hello, World!"
for i in message:
    print(i)    


# Example 3:

message = "Hello, Wolrd!"
length = len(message)
for i in range(length):
    print(i)

# Example 4:

rows = 6
for i in range(1,rows+1):
    print(" "*(rows-i),end="")
    print(" * " * i)    