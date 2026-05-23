#Understanding the fundamentals of python


course = "Python Programming" # this is an example of a variable
print(len(course)) #the len() is used to determine the length of a string
print(course[1])
print(course[1: -3]) #the [] is used to get access to a specific character in a string

#escape sequence
course = "Python \"Programming" #this is an escape sequence
print(course)
# types of escape sequence
# \', \", \\ and \n (this takes us to a new line)
course = "Python \nProgramming"
print(course)

#formatted strings
first = "Nnamdi"
last = "Muna"
full = first + " " + last # this process is known as concatenation and is outdated instead we'll use formatted strings method
print(full)

first = "Nnamdi"
last = "Muna"
full = f"{first} {last}" #this is the formatted strings method, we use f" and {}, when using formatted strings you can put any valid expression in between {}
print(full)


#string methods, #everything in python is an object and each object has functions we call methods that can be accessed through the dot notation
course = 'Python Programming'
print(course.lower()) #.lower() converts the text into lower case and vice versa
print(course.upper()) 
print(course.strip()) #.strip() is a method that helps to remove trailing whitespace 
print(course.find('Pro')) #.find("") is a method that helps to find the index of a character
print(course.replace("P", "J")) #.replace("") is a method that helps the replace a certain character with another character
print("Pro" in course) # in helps to check for the existence of a character in a string, it returns a boolean, the difference between this and find is that find returns an index
print("drink" not in course) #self explanatory


#numbers, there are three types of numbers in python; intergers, floats(decimals) and then complex numbers(eg 1+2j, we use j to represent complex numbers)
#arithmetic operators
print(10 + 3)
print(10 - 3)
print(10 * 3)
print(10 / 3) #this returns a floating number i.e decimal
print(10 // 3) #this double slash returns an interger 
print(10 % 3) # % represents modulus
print(10 ** 3) # ** represents exponent i.e 10 raise to the power of three
#augmented assignment operator
x = 10 
x = x + 3
x += 3 #the augmented assignment operator method, output would still be 13


#functions for working with numbers
print(round(2.9)) #round() is used to round up a number
print(abs(-2.9)) #abs() is used to return the absolute value of a number
#we only have a handful of functions, so if you're working with complex mathematical calculations you're required to use a math module, but before using the module you have to import it
import math #to import math module
print(math.ceil(2.2)) #to get the ceiling of a number, check out the other math modules from google and their functions


#type conversion
#x = input("x: ") 
#print(type(x)) : the function type outputs the data type of a string
#y = x + 1 
# #there will be a problem with the code therefore to fix it we do....

#x = input("x: ") 
#y = int(x) + 1 
#print(f"x: {x}, y: {y}")


#fundamentals of computer programming
#comparison operators, this is basically just to return a true or false
"bag" > "apple" #true
"bag" == "BAG" #false 

#conditional statements
temperture = 35
if temperture > 30:
    print("it's warm")
print("done")
#for multiple conditions
temperture = 27
if temperture > 30:
    print("it's warm")
elif temperture > 20:
    print("it's nice")
else:
    print("it's cold")



#ternary operators; this is like an easier way of writing the conditional statements
age = 22
message = "eligble" if age >= 18 else "Not eligible"
print(message)

#logical operators, we have three used in python : and, or, not, 
high_income = True
good_credit = True
if high_income and good_credit: #for the and operator both variables must be true for the result to be true
    print("Eligible")
else:
    print("Not eligible")

high_income = False
good_credit = True
if high_income or good_credit: #for the or operator as long as one of the variables is true the result would be true
    print("Eligible")
else:
    print("Not eligible")

high_income = False
good_credit = True
student = True
if not student: #for the not operator it simply inverses the value of a boolean
    print("Eligible")
else:
    print("Not eligible")

#for a complex operation involving all the three operators
high_income = False
good_credit = True
student = True
if (high_income or good_credit) and not student: 
    print("Eligible")
else:
    print("Not eligible")

#short circuit evaluation here it simply evaluates the line of code and as soon as one expression interprets false the evaluation stops(for the and operator) for the or operator if one expression interprets true the evaluation stops
if high_income and good_credit and not student: 
    print("Eligible")

#in python logical operators are short circuit



#chaining comparison operators
# let's assume age should be between 18 and 65
age = 22
#if age >=18 and age < 65:   the harder way of writing
if 18 <= age < 65: #  easier way 
    print("eligible")



#for loop, this is simply used for repetiion instead of retyping the same message over and over again
for number in range(5):
    print("Efootball", number + 1, (number + 1) * "*") #instead of using the +1 we can do ...

for number in range(1, 5, 2):  #starts at 1 and ends at 4, then it counts/skips in 2's
    print("Efootball", number, number * "*")



#nested loops (simply putting one loop inside another)
for x in range(5):  #outer loop
    for y in range(3):  #inner loop
        print(f"({x}, {y})")
#python executes the inner loop first before the outer loop

#iterables
for x in "Python":
    print(x)
for x in [1,2,3,4,5]:
    print(x)


#while loop,  a loop that continues as long as a condition is met 
number = 100
while number > 0:
    print(number)
    number //= 2
    