# Sets

''' {} its dinoted set operations
     set don't allow dulpicates
     no index, its unordered
     don't allow mutable objects like list, dict
     
     METHODS:
     add() - to add single element
     update() - to add multiple elements
     remove() - to remove element
     discard() - to remove element
     pop() - to remove random element
     clear() - to clear the set
     
     OPERATIONS:
     union() - to join two sets
     intersection() - to get common elements
     difference() - to get different elements
     symmetric_difference() - to get non common elements
     issubset() - to check whether the set is subset of another set
     issuperset() - to check whether the set is superset of another set
     isdisjoint() - to check whether two sets have no elements in common
     '''

# example 1:
s = {1,2,3,4,5,}
s.add(8)
print(s)
s.update([9,10,11])
print(s)
s.remove(4)
print(s)
s.discard(5)
print(s)
s.pop()
print(s)
s.clear()
print(s)


# example2:
s1 = {1,2,3,4,5}
s2 = {4,5,6,7,8}
print(s1.union(s2))
print(s1.intersection(s2))
print(s1.difference(s2))
print(s1.difference_update(s2))
print(s1.symmetric_difference(s2))
print(s1.issubset(s2))
print(s1.issuperset(s2))
print(s1.isdisjoint(s2))
