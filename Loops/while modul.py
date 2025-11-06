i = 1
t = 0
while i <= 10:
    t += i
    i += 1
print(t)    


num = 1234
rev = 0
while num > 0:
    digit = num % 10
    rev = rev * 10 + digit
    num //= 10
print("reversed number:",rev)    



# imported questions:

while True:
    name = input("Enter your name(type 'stop' to quit):")
    if name.lower() == "stop":
        break
    print("hello",name)
    ''' 
    print("Hi",name) 
    print("How Are You",name) 
    print("I'm Fine",name) 
    print("What About your day",name) 
'''
# password:     

password = "1234"
attempts = 3

while attempts > 0:
    user_input = input("Enter password:")
    if user_input == password:
        print("Login successful")
        break
    else:
        attempts -= 1
        print("Wrong password. attempts left:", attempts)
else:
    print("Account locked")        



# same as too do tist app
while True:
    print("\n---MENU ---")
    print("1. Add")    
    print("2. Subtract")    
    print("3. Exit")

    choice = input("Enter choice:")

    if choice == "1":
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        print("Result:",a+b)
    elif choice == "2":
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))  
        print("Result:",a-b)

    elif choice == "3":
        print("Existing...")
        break
    else:
        print("Invaild choice, try again!")       






# number guess:
secret = 7
guess = None
while guess != secret:
    guess = int(input("Guess a number (1-10):"))
    if guess < secret :
        print("Too low!")
    elif guess > secret:
        print("Too high!") 
    else:
        print("Correct!") 

# names stored (imp)*****

names = []
while True:
    name = input("Enter a name (or 'stop' to finish):") 
    if name.lower()=="stop":
        break
    names.append(name)

print("Name entered:",names)           
