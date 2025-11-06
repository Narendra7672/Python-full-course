'''create a program that takes the marks of a student in different as input calculate the total marks
and average and then display the corresponding grade based on the average'''

s1 = int(input("marks in math:"))
s2 = int(input("marks in science:"))
s3 = int(input("marks in english:"))
total_marks = s1+s2+s3
average_marks = total_marks/3
print(f"Total marks: {total_marks}")
print(f"Average marks: {average_marks}")

if average_marks >= 90:
    print("Grade: A")
elif average_marks >= 70:
    print("Grade: B")
elif average_marks >= 60:
    print("Grade: C")
else:
    print("Fail")            
