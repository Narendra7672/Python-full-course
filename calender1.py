import calendar
year = int(input("Enter year:"))
month =int(input("Enter month:"))
print(calendar.month(year,month))



days = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]

#print header
for d in days:
    print(d, end="\t")
print()

# assume month starts on wed day
start_day = 3
total_days = 30
day = 1
# print weeks
for week in range(6):
    for d in range(7):
        if week == 0 and d < start_day:

            print("\t", end="")
        elif day <= total_days:
            print(day, end="\t")
            day += 1
        else:
            print("\t",end="")
    print()                