# Single inharitance :

'''
in single inharitance. one child class inharitance from one parent class '''

# Example 1:

class parent:
    def fun1(self):
        print("this is parent class")

class child(parent):
    def fun2(self):
        print("this is child class")

obj = child()
obj.fun1()                
obj.fun2()      


# Example 2:

class vehicle:
    def start(self):
        print("vehicle is start")

class car(vehicle):
    def drive(self):
        print("car is moving")

obj = car()
obj.start()
obj.drive()                