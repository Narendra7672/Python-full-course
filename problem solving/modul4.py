# write a program that takes a string input from the user and counts the number of vowels in the string

s = input("enter the string:")
s1 = s.lower()
a = s1.count('a')
e = s1.count('e')
i = s1.count('i')
o = s1.count('o')
u = s1.count('u')
print(f"Number of vowels: {a+e+i+o+u}")