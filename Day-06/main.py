customer_age = int(input("Enter Age :"))


if customer_age < 5 or customer_age > 100:
    print("Shopping Rejected!") 
else:
    shopping_amount = int(input("Enter Shopping Amount : "))
    if shopping_amount >= 5000:
        if customer_age >= 18 and customer_age <= 100:
            discount = (shopping_amount * 20) / 100
            payable_amount = shopping_amount - discount
            print("\nYou Have 20% Discount")
            print("Total Payable Amount : ",payable_amount)
        elif customer_age < 18 and customer_age >= 5:
            payable_amount1 = shopping_amount
            print("Total Payable Amount is : ",payable_amount1)
        else:
            print("You Can't Buy anything.")
    elif shopping_amount < 5000 and shopping_amount > 0:
        if customer_age >= 18 and customer_age <= 100:
            payable_amount1 = shopping_amount
            print("Total Payable Amount is : ",payable_amount1)
        elif customer_age < 18 and customer_age >= 5:
            payable_amount1 = shopping_amount
            print("Total Payable Amount is : ",payable_amount1)
    else:
        print("Invalid payment! Amount must be greater than 0.")
