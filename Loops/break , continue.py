# Break:

''' if during the execution of the loop python interpreter encounters break.
if immediately the loop execution and exits out of it

Syntax:
while condition:             # any condition
    # code block
    if condition:
        break # exit the loop'''

# Example 1:

candies = 10
for i in range(candies):
    print("Giveng a candy to a friend")
    if candies - i == 5:
        print("Only 5 candies left.stopping the distrubution")
        break



# Continue:
'''continue statement is used to skip the rest of the current itteration in a loop and move to the next itteration immediatly

Syntax:
while condition  # code block inside the loop
    if some_condition:
        continue # skip this itteration
    '''


# Example :

candies = 10
for i in range(candies):
    if candies - i == 5:
        print("stop this")
        continue
    print("Giveng the candy to a friend")