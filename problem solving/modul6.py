#palindrome program

s = input("Give a string:")
reverse = s[::-1]
if reverse == s:
    print("It is a palindrome.")
else:
    print("It is not a palindrome.")    