#DATA TYPES 

a = 10292 # a is an integer

b = 80.573 # b is floating point

c = "Harry puttar" #string

d = True # boolean 

e = None # to specify nothing 


#ARITHMETIC OPERATIONS 
a = 9
b = 70
c = a*b
print(c)

#ASSIGNMENT OPERATORS 
a = 4-2
print(a)
b = 23
# b += 3 #Increment the value of b by 3 and assign it to b 
# b -= 3 #Decrement the value of b by 3 and assign it to b 
b *= 3 #Multiply the value of b by 3 and assign it to b 
print(b)

#COMPARISON OPERATORS -- RETURN VALUE ALWAYS BOOLEAN 
d = 5<4
print(d)

#LOGICAL OPERATORS

e = True or False
e = True and False

print(e)

print(not(False))

#TYPE() FUNCTION AND TYPECASTING 
a = "Saniya Baby"
print (type(a))

b = "31.2"
print (type(b)) #this will also give string 

c = float("31.2")
print (type(c)) 

#we con convert the data type by typecasting


#TAKING INPUTS FROM THE USER 
a = int(input("Enter number 1 :"))
b = int(input("Enter number 2 :"))
#if we dont specify like  this it will concatenate the two numbers and will treat them as strings 
sum = ("sum of 2 numbers is", a + b)
print(sum)