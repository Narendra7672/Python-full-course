# Multiple inharitance:
'''
 in multiple inharitance a class can inherit features (methods,variables) from more than one parent class
 
       parent1     parent2
       
       
              child'''

class father:
    def fun1(self):
        print("this is father's class")

class mother:
    def fun2(self):
        print("this is mother's class")

class child(father, mother):
    def fun3(self):
        print("this is child class")

obj = child()
obj.fun1()                        
obj.fun2()                        
obj.fun3()                        