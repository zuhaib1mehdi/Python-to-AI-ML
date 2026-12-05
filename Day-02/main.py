# Task No 5 ---->  Real-world mini project
# Create a simple Shopping Calculator
# Requirements:-
#       1.Product price
#       2.Quantity
#       3.Calculate total price  
#       4.Customer pay few amount, then calculate remaning balance

print("======== Simple Shopping Calculator ========" )
product_price = float(input("Enter Product Price : "))
quantity = float(input("Enter Quantity of Product : "))

total_price = product_price * quantity
print("Total Price is : ",total_price)

pay_amount = float(input("Enter Pay amount :- "))

extra_payment = pay_amount-total_price
remaining_balance = total_price - pay_amount

if total_price < pay_amount:
    print("Your Change is : ",extra_payment)
elif total_price > pay_amount:
    print("Remaining Balance is :",remaining_balance)
else:
    print("Payment Complete")
#print(f"Remaning Balance : {remaning_balance:.2f}")




# I make a variables (product_price,quantity) and i use input() function to take
# input from user and the input() function take input from user 
# by default string datatype, and i use datatype conversion conept to convert
# string datatype into float datatype, i can convert string datatype into int,
# but i can convert into float because some product price in decimal 
# in this reason i convert into float data type.
# i use if else condition because:
# if a customer pay extra payment, customer have no change then give change.
# if a customer pay amount less of total amount then show remaning balance.