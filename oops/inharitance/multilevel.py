# Multi level inharitance:
'''
in multi level inharitance. a class is derived from another derived class.

*  grandparent → parent → child'''

# Example 1:
class parent:
    def fun1(self):
        print("this is parent class")

class child(parent):
    def fun2(self):
        print("this is child class")

class grandchild(child):
    def fun3(self):
        print("this is grandchild")

obj = grandchild()
obj.fun1()                
obj.fun2()                
obj.fun3()                