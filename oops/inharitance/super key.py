# Super Key use:

class A:
    def __init__(self):
        print("this is father's class")

    def fun2(self):
        print("this is mother's class")
 
           

class B(A):
    def __init__(self):
        print("this is father's class") 
        super(). __init__()    

    def fun3(self):
        print("this is child class")

obj = B()
obj.fun2()
obj.fun3()