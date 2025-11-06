# TUPLES:

''' 
1> a TUPLE is an ordered immutable collections os elementes in python
2> it is similar to a list but the main difference is that tuple cannot be changeed after crestion 
3> once a tuple is created you cannot add , remove, or modify its elements
'''

# Example:

n = (1,2,3,4,[1,2,3],"narendra")
print(n[3])
print(n[5][3])
print(n[4][1])
print(n[-1])
print(n[:5:2])


# example 2:

n = (1, 2, 3, 4, 5)
m = (0, 9, 8, 7, 6)
print(n + m)
result = n + m
print(result.count(4))