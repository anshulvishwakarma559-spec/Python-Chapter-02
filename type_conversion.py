#Type  conversions / Type Casting 

#Type conversion means changing one data type to another. 
'''Implicit Conversion (Automatic)
    - Python automatically convert smaller data types to larger ones to prevents data loss. '''
#Practice Question: 
x = 5  #[int]
y = 2.34   #[float]
z = x + y  #[Python converts int -> float]
print(z)   #[7.34]

'''Explicit Conversion (Manual)
    - Manually convert data types using built in functions: '''
#Practice Question: 
x = "10"
y = int(x)  #[str -> int]
print(y+2)  #[output -> 12]
# Common function: int(), float(), str(), bool().

#Practice Question: Take a number as input, convert it to a float, and print both the original and converted value with their data types.

input1 = input("Enter input1: ")
print("Original  value of input1  is : ",input1,"Data Type is : ",type(input1))
print("Converted value of input1 is : ",float(input1),"Data type is : ",type(input1))
