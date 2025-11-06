# ARITHMATIC OPERATOR

# (+) ADDITION: Adds two operands
# (-) SUBTRACTION: Subtracts the right operand from the left operand
# (*) MULTIPLICATION: Multiplication two operands
# (/) DIVISION: Divides the left operand by the right operand
# (//) FLOOR DIVISION: divides the left operand by the right operand & rounds down to the nearest integer
# (%) modulo: returns the remainder of the division
# (**) EXPONENTIATION: raises the left operand to the power of the right operands

a = 24
b = 56
result = a+b
print(result)

a = 24
b = 56
result = a-b
print(result)

a = 24
b = 56
result = a*b
print(result)

a = 24
b = 56
result = a/b
print(result)

a = 24
b = 56
result = a//b
print(result)

a = 24
b = 56
result = a%b
print(result)

a = 24
b = 56
result = a**b
print(result)

# take user input

a = int(input("enter the value:"))
b = int(input("enter the value:"))
print("addition:",a+b)
print("subtraction:",a-b)
print("multiplication:",a*b)
print("division:",a/b)
print("floor division:",a//b)
print("modulas:",a%b)
print("exponention:",a**b)