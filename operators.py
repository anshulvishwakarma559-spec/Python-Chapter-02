#Operators in python 

#Operators perform operations on variables and values.
'''
    Type              Example                      Description
Arithmetic         +, -, *, /, //, %, **          Math operators(** for power)
Comparision        ==, !=, <, >, <=, >=       Compare values, returns True or False 
Logical            and, or, not               Combine conditions
Assignment         =, +=, -=, *=, /=          Assign and modify values'''

num1 = int(input("Enter the value of num1 : "))
num2 = int(input("Enter the value of num2 : "))
#Arithmatic operators:
add = num1 + num2
subs = num1 - num2
multi = num1 * num2 
divi = num1 / num2
remen = num1 % num2
pow = num1**num2
print()
print("The sum of num1 and num2 is : ",sum)
print("The subtract of num1 and num2 is : ",subs)
print("The multiply of num1 and num2 is : ",multi)
print("The divide of num1 and num2 is : ",divi)
print("The remainder of num1 and num2 is : ",remen)
print("The power of num1 and num2 is : ",pow)

#Comparision operators: 
print()
print("Num1 is == num2: ",num1 == num2)
print("Num1 is != num2: ",num1 != num2)
print("Num1 is > num2: ",num1 > num2)
print("Num1 is < num2: ",num1 < num2)
print("Num1 is <= num2: ",num1 <= num2)
print("Num1 is >= num2: ",num1 >= num2)

#Logical operators: 
print()
print("Num1 == num2 and Num1 != num2 is: ",num1 == num2 and num1 != num2)
print("Num1 < num2 and num1 > num2 is: ",num1 < num2 and num1 > num2)
print("Num1 <= num2 and num1 >= num2 is: ",num1 <= num2 and num1 >= num2)
print("Num1 == num2 or num1 != num2 is: ",num1 == num2 or num1 != num2)
print("Num1 < num2 or num1 > num2 is: ",num1 < num2 or num1 > num2)
print("Num1 <= num2 or num1 >= num2 is: ",num1 <= num2 or num1 >= num2)
print("not num1 == num2 is: ",not(num1 == num2))
print("not num1 != num2 is: ",not(num1 != num2))
print("not num1 < num2 is: ",not(num1 < num2))
print("not num1 > num2 is: ",not(num1 > num2))
print("not num1 <= num2 is: ",not(num1 <= num2))
print("not num1 >= num2 is: ",not(num1 >= num2))

#Assignment operators 

a=2 
b=3

a=a+6
a+=6

b=b-1
b-=1

a=a/4
a/=4

b=b*2
b*=2