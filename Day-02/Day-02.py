# Task No 1 ---->  Arithmetic Operators
# Create a 2 variables (a,b) and perform arithematic operations (+,-,*,/,//,%,**).
# Task No 2 ---->  Comparison Operators
# Create a 2 variables (x,y) and perform comparison operations. Such as (==,!=,>,<,>=,<=).
# Task No 3 ---->  Lodical Operators
# Create a two (2) variables (age,has_id) and check conditions (AND,OR,NOT)
# Task No 4 ---->  Assignment Operators
# Create a variable (p = 2), then apply (+=7,-=2,*=4)
# Task No 5 ---->  Real-world mini project
# Create a simple Shopping Calculator
# Requirements:-
#       1.Product price
#       2.Quantity
#       3.Calculate total price  
#       4.Customer pay few amount, then calculate remaning balance


# Task No 1 ---->  Arithmetic Operators
a = 4
b = 2
add = a + b
print("Adition:-",add)
subtract = a - b
print("Subtraction:-",subtract)
multiply = a * b
print("Multiplication:-",multiply)
divide = a / b
print("Division:-",divide)
modulus = a % b
print("Remainder :-",modulus)
power = a ** b
print("Square of 4:-",power)
divided = a // b
print("Division :-",divided)

# Task No 2 ---->  Comparison Operators
x = 12
y = 7

print(x==y)
print(x!=y)
print(x>y)
print(x<y)
print(x>=y)
print(x<=y)

# Task No 3 ---->  Lodical Operators
age = 20
has_id = True

print(age >=18 and has_id)      # True
print(age <= 15 or has_id)      # True
print(not(age >= 15 ))          # False

# Task No 4 ---->  Assignment Operators

p = 2
# value of "p" is 2
print(p)    #2
p+=7
# value of "p" is 9, because the first value of p(2) and second value of p (7) are sum.
print(p)    #9
p-=2
# value of "p" is 7,because the updated value of p(9) and third value(2) are subtract..
print(p)    #7
p*=4
# value of "p" is 28,because the updated value of p(7) and fourth value(4)are multiplicaton.
print(p)    #28
p/=2
# value of "p" is 14.0,because the updated value of p(28) and fifth value(2)are division.
print(p)    #14.0
