#Data types in python 

'''Python has several built in data types. they define the type of value a variable holds.

    Types               Example                    Description
int                x = 10                      Whole numberrs(positive or negatives)
float              y = 3.14                    hold numbers with decimals
str                name = "Khushi              Sequence of character
bool               flag = True                 Logical values: True or False.
complex            a+ib                        Real or imaginary values 
'''    
#It is also known as fundamental data types.
#Note: Use the type() function to check a variable data type. For example: 

a = 10
b = "anshul"
c = 3.14
d = complex(2,5)
print("Value of a is: ",a)
print("Value of b is: ",b)
print("Value of c is: ",c)
print("Value of d is: ",d)
print("Data type of a is: ",type(a))
print("Data type of b is: ",type(b))
print("Data type of c is: ",type(c))
print("Data type of d is: ",type(d))
ab = input("Enter:")
bc = int(input("Enter: "))
cd = float(input("Enter: "))
print("Value of ab is: ",ab)
print("Value of bc is: ",bc)
print("Value of cd is: ",cd)
print("Data type of ab is: ",type(ab))
print("Data type of bc is: ",type(bc))
print("Data type of cd is: ",type(cd))

#Sequential Data Types : Tuple, List, Set, Dictionary 
#Dictionary : It is key value of pairs.
