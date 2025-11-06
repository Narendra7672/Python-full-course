# Local Scope:

'''
Variables defined inside a function have a local scope.
they are accessible only within the function where they are defined and not from outside the function.'''

# example:

def my_function():
    local_var = 5
    print(local_var)
my_function() 
#print(local_var)   