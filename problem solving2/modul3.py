# print even numbers from 1 to n:

n = int(input("Given a n value:"))
i = 1
while i<= n:
    if (i % 2 == 0):
        print(f"Even number:{i}")
    i += 1    


# print odd numbers from 1 to n:

n = int(input("Given a n value:"))
i = 1
while i<= n:
    if not (i % 2 == 0):
        print(f"Odd number:{i}")
    i += 1        