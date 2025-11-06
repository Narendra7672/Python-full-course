# Global Scope:
'''
Variables defined outside of any function or block have a global scope.
they can be accessed from anywhere in the program including inside functions.
'''

# Example:

global_var = 10
def my_function():
    print(global_var)
print(global_var)    