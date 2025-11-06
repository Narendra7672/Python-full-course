#print reversed order:

text = "hello"
rev = ""
for char in text:
    rev = char + rev
print("reversed:",rev)    


for i in range(1,6):
    for j in range(1,i+1):
        print("*",end=" ")
    print()    

# print maximum number:
num = [12,67,37,86,98,35,25,736,7263,3846,45,36437,8237,6456,73456]
max_num = num[0]
for n in num:
    if n>max_num:
        max_num = n
print(max_num)        



# minmum number:
num = [12,67,37,86,98,35,25,736,7263,3846,45,36437,8237,6456,73456]
min_num = num[0]
for n in num:
    if n<min_num:
        min_num = n
print(min_num)        


for i in range(1,10):
    if i == 5:
        break
    print(i)


squeres = [x**2 for x in range(1,6)]
print(squeres)


courses = {
    "AI": ["python","ML","DL"],
    "Cloud": ["AWS","Azure","GCL"]
}
for course,topics in courses.items():
    print(course, "includes:")
    for t in topics:
        print("-", t)