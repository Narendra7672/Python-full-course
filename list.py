# lists:

name = ["narendra", "aravind", "sai", "chandhu"]
print(name)
print(name[0])
print(name[-1])
print(name[1:3])
print(name[:2:1])
print(name[1][2])
print(name[3].upper())

l = [1, 2, 3, 4, 5]
l2 = [0, 9, 8, 7, 6, "narendra"]

print(l.append(7))
print(l.insert(1, 676))
print(l.remove(4))
print(l.pop())
print(l2.index(7))
print(l2.count(5))
print(l.sort())
print(l.reverse())
print(l,l2)
sum =  [0]+[1]+[2]+[3]+[4]
print(sum)


n = [1, 2, 3, 4, 5]
sum = 0
for i in n:
    
    sum = sum + i
print(sum)  


m = [87, 24,56,77,23,321,2434,4554,665677,677677,786756,6456,2,5555,2,2132]

max_value = max(m)
min_value = min(m)
print(f"maximum value:{max_value}")
print(f"manimum value:{min_value}")


inp = input().split(',')
l = [int(item) for item in inp]
newL = []
for i in l:
    if i in newL:
        continue
    else:
        newL.append(i)
print(newL)