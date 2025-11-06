# oops:object orianted program system

'''
# classes and objects:

  1> A blueprint to create objects.
  2> the "object" is the base class in python.
  3> the "class" keyword is used to crete a class. '''

class Narendra:
    c = 87
    def Account(self):
        a = 10
        b = 76
        print(a+b)
obj = Narendra()
obj.Account()  
print(obj.c)  

# example 2:

class Mobile:
    def __init__(self, brand, ram, battery, price):
        self.brand = brand
        self.ram = ram
        self.battery = battery
        self.price = price

    def display(self):
        print("Brand:",self.brand)
        print("Ram:",self.ram)
        print("Battery:",self.battery)
        print("Price:",self.price)
        print("----------------")
    
obj = Mobile('vivo', '64gb', '4000mah', '15000')
obj.display() 

# you have multiple brand mobiles print like below

obj2 = Mobile('IQ', '128gb', '5000mah', '18000')
obj2.display()       



# example 3:
'''
class Mobile:
    def __init__(self, brand, ram, battery, price):
        self.brand = brand
        self.ram = ram
        self.battery = battery
        self.price = price

    def display(self):
        print("Brand:",self.brand)
        print("Ram:",self.ram)
        print("Battery:",self.battery)
        print("Price:",self.price)
        print("----------------")
        
    
a = input()
b = input()
c = input()
d = input()
    
        
obj = Mobile()
obj.display() '''


# example :

class Student:
    def __init__(self, name, grade, branch, year):
        self.name = name
        self.grade = grade
        self.branch = branch
        self.year = year

    def Display(self):
        print("Name:",self.name)    
        print("Grade:",self.grade)    
        print("Branch:",self.branch)    
        print("Year:",self.year)

obj = Student('Narendra', 'A', 'ECE', '4th year')
obj.Display()            

        

class Solution:
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c
        

    def printValues(self):
        print(self.a)
        print(self.b)
        print(self.c)
        
        
obj = Solution('5', '10', '15')
obj.printValues()
