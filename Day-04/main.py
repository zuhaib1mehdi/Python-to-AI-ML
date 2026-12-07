# Discount Calculator Program

# Step 1: Take customer's age
customer_age = int(input("Enter your age: "))

# Step 2: Validate age
if customer_age <= 0 or customer_age > 100:
    print("Invalid age! Please enter a valid age between 1 and 100.")
else:
    # Step 3: Take shopping amount
    shopping_amount = float(input("Enter shopping amount: "))

    # Step 4: Validate shopping amount
    if shopping_amount <= 0:
        print("Invalid shopping amount! Amount must be greater than 0.")
    else:
        # Step 5: Check age eligibility
        if customer_age >= 18:
            # Eligible customer -> apply discount
            if shopping_amount >= 5000:
                discount = (shopping_amount * 20) / 100
                payable_amount = shopping_amount - discount
                print("\nYou have 20% Discount")
                print("Discount Amount :", discount)
                print("Payable Amount  :", payable_amount)
            else:
                discount = (shopping_amount * 10) / 100
                payable_amount = shopping_amount - discount
                print("\nYou have 10% Discount")
                print("Discount Amount :", discount)
                print("Payable Amount  :", payable_amount)

            # Step 6: Take payment from customer
            customer_pay = float(input("\nEnter your payable amount: "))

            if customer_pay <= 0:
                print("Invalid payment! Amount must be greater than 0.")
            elif customer_pay < payable_amount:
                remaining = payable_amount - customer_pay
                print("Remaining Payable Amount :", remaining)
            elif customer_pay > payable_amount:
                return_amount = customer_pay - payable_amount
                print("Return Amount :", return_amount)
            else:
                print("Payment Completed")

        else:
            # Age below 18 -> Not eligible for discount
            print("\nNot Eligible")
            print("Payable Amount :", shopping_amount)

            customer_pay = float(input("Enter your payable amount: "))

            if customer_pay <= 0:
                print("Invalid payment! Amount must be greater than 0.")
            elif customer_pay < shopping_amount:
                remaining = shopping_amount - customer_pay
                print("Remaining Payable Amount :", remaining)
            elif customer_pay > shopping_amount:
                return_amount = customer_pay - shopping_amount
                print("Return Amount :", return_amount)
            else:
                print("Payment Completed")