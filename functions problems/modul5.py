# tempareture converter:

def tempareture_converter(temp, unit):
        if unit == 'c':
           kelvin = temp + 273.15
           fahrenheit = (temp * 9/5) + 32
           print(f"Temperature in Fahrenheit:{fahrenheit}\n Temperature in Kelvin:{kelvin}")
        elif unit == 'k':
           celsius = temp - 273.15
           fahrenheit1 = (temp - 273.15) * 9/5 + 32
           print(f"Temperature in Fahrenheit:{fahrenheit1}\n Temperature in celsius:{celsius}")
        elif unit == 'f':
           celsius1 = (temp - 32) * 5/9
           kelvin1 = (temp - 32) * 5/9 + 273.15


           print(f"Temperature in Kelvin:{kelvin1}\n Temperature in celsius:{celsius1}")
        else:
           print("invalid unit try again!..")   

x = int(input("Enter the temperature:"))
y = input("Enter the units:")
tempareture_converter(x, y)            