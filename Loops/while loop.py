''' the While loop Executeds a block of code as long as a specified condition is true.
it continuously checks the condition before each iteration and steps when the condition becomes false.

Syntax:
while condition:
    # code block to be executed repeatedly'''

# Example 1:

c = 10
while c > 0:
    print("candies are avalable in the box!")
    c -= 1
    print(f"candies left in the box:{c}")


# Example 2:
count = int(input("Enter the number:"))
while count > 0:
    print("chacolates are avalable in the plate!")
    count -= 2
    print(f"chocolates left in the plate:{count}")


