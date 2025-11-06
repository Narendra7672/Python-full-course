# calculate the factorial of a number:

n = int(input("Enter the n value:"))
factorial = 1
while n > 0:
    factorial = factorial * n
    n -= 1
print("Factorial is:", factorial)    



# calculate the factorial of a number using for loop:

n = int(input("Enter the n value:"))
factorial = 1
for i in range(n, 0, -1):
   factorial = factorial * i
print("Factorial is:", factorial)   