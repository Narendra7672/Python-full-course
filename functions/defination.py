# FUNCTIONS:

'''
⇨ function are block of organised reusable code that perform a specific task.
⇨ its dividing a complex problem into smaller chunks makes our problem easy to understand and reuse.

# Declaration / defining:

you define a function using the def kryword followed by the function name, and paranthesis(),and colon:

syntax:
def function_name(parameters):
    # function body
    
    
# function call:

to execute a function and run the code inside it, you call the function by using its name 
follwed by paranthesis().

syntax:
function_name(arguments)
    '''


# Exmaple 1:

def sum (a, b):   # a , b 's are parameters
    print("Sum is:",a+b)
sum(4,6)    # 4,6 's are arguments


''' 
# Return statement:
 function can return a value using the return statement. returned value can be assigned to a 
 variable or used in expressions.'''

# example 2:

def multiply(x, y):
    return x * y
result = multiply(5, 6)
print(result)