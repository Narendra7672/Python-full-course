# Hierarchical inharitance:

'''
 in hierarchical inharitance multiple child classes inherit from the same parent class.
 
                         parent
                   
                 child1    child2   child3              '''

class parent:
    def fun1(self):
        print("this is parent class")


class child1(parent):
    def fun2(self):
        print("this is child1 class")


class child2(parent):
    def fun3(self):
        print("this is child2 class")

class child3(parent):
    def fun4(self):
        print("this is child3 class") 

obj = child1()
obj.fun1()                       
obj.fun2() 
obj = child2()                      
obj.fun3()                       
obj = child3()
obj.fun4()
