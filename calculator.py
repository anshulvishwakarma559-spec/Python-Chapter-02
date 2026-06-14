#Create a calculator capable of performing addition, subtraction, multiplication, and division operations on two numbers. Your program should format the output in a readable manner! 

a = int(input("Enter value of a: \n"))   #user input 
b = int(input("Enter value of b: \n"))

add = a+b   #perform operations 
sub = a-b
multi = a*b

if (b !=0):   #If value of b is 0 
    div = a/b
else:
    div = "Undefined (division by zero)"

print("\n----- Calculator Result -----\n")

print("Sum of a and b is            :", add)   #Print  output
print("Subtraction of a and b is    :", sub)
print("Multiplication of a and b is :", multi)
print("Division of a and b is       :", div)
