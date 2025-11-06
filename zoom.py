'''
n = [3,4,5,6,7]
left = 0 
right = len(n)-1
while left < right:
    n[left],n[right] =n[right],n[left]
    left += 1
    right -= 1

print(n)

s = n[::-1]
print(s)

print(n[2:])

'''
name, age, num = "Narendra", 22, 786687

print(age)
print(name)
print(num)

