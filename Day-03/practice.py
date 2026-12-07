# Practice Previous topic

# Task 1
student_name = "Zuhaib Mehdi"
student_age = 20
student_marke = 1000
print(type(student_name))
print(type(student_age))
print(type(student_marke))

# Task 2
name = input("Enter Your name : ")
age = int(input("Enter Your Age : "))
city = input("Enter Your City : ")
print(f"Your name is {name} and Age is {age}. You Belong to {city}.")
# Task 3 & 4
num1 = int(input("Enter Value 1 : "))
num2 = int(input("Enter Value 2 : "))
total_sum = num1 + num2
print(total_sum)
# Task 4
subtraction = num1 - num2
print(subtraction)
multiplication = num1 * num2
print(multiplication)
division = num1 / num2
print(round(division,2))
modulus = num1 % num2
print(modulus)
power = num1 ** num2
print(power)

# Task 5 — Comparison Operators
num3 = 12
num4 = 10
print(num3 > num4)
print(num3 == num4)
print(num3 <= num4)
# Task 6 — Logical Operators


print(student_age >= 18 and student_marke >= 50)
# Task 7 — If, Elif, Else

user_marke = int(input("Enter marks : "))


if user_marke <= 100 and user_marke >= 90 :
    print("Grade A")
elif user_marke <= 89 and user_marke >= 80 :
    print("Grade B")
elif user_marke <= 79 and user_marke >= 70 :
    print("Grade C")
elif  user_marke <= 69 and user_marke >= 60 :
    print("Grade D")
elif user_marke < 60 and user_marke >= 0:
    print("Fail")
else:
    print("Invalid marks ")

# Task 8 


pin = int(input("Enter PIN Number : "))
balance = 2500000

if pin == 248:
    print("Your Account Balance is : ",balance)
else:
    print("Your PIN is Incorrect")





    



    